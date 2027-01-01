#!/usr/bin/env python3
"""Build a vertical 9:16 Short from still images + Piper narration. Free: Piper, Pillow, ffmpeg.

Usage:
    python3 pipeline/make_short.py SPEC.json OUTPUT.mp4 [--voices-dir DIR] [--keep-work DIR]

SPEC.json:
{
  "voice": "joe",                         # joe (Forgotten & Found) or kristin (Sleepy Meadow)
  "speed": 1.0,                           # Piper length-scale, >1 = slower (1.0 suits joe)
  "gap": 0.25,                            # seconds of silence between narration lines
  "lines": ["Sentence one.", "Sentence two."],   # narration, one entry per caption block
  "shots": [                              # stills in order; each covers whole narration lines
    {"image": "path.png", "lines": [0, 1],
     "cx": [0.5, 0.6], "cy": [0.5, 0.5], "zoom": [1.0, 1.15]}
  ],
  "captions": true,
  "lufs": -14                             # optional: bring the sound to this loudness
}

A shot may also have "heavy": "TWO WORDS|MORE": big yellow words ("|" = new line) over the lower half,
above the captions, for the first frame. A "square" shot may have "span": [left, right] (fractions of the
source width) to show that whole slice, still, instead of the square crop (so nobody is cut off).

Pan/zoom: cx/cy are the window centre as a fraction of the source image, start -> end of the
shot; zoom 1.0 = the full image height (cropped to 9:16), 1.15 = 15% closer. A source that is
already 9:16 just uses cx 0.5. Two extras per shot: "square": true shows a wide picture as a sharp
square over a dark blurred copy of itself, and "label": "AI illustration" puts small words at the
top (required on AI pictures of history). Nothing here uploads or publishes anything.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_narration import VOICES  # noqa: E402

W, H, FPS = 1080, 1920, 30
SQUARE_Y = 290            # top of the picture in a "square" shot; captions sit just under it
FONT_CANDIDATES = [
    "/System/Library/Fonts/Avenir Next.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def caption_chunks(text, max_words=3):
    """Split a narration line into short on-screen caption chunks (<= max_words each)."""
    words = text.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or re.search(r"[.!?,;:]$", w):
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def chunk_windows(chunks, start, end):
    """Time each chunk inside [start, end] in proportion to its character count."""
    total = sum(len(c) for c in chunks) or 1
    t, out = start, []
    for c in chunks:
        d = (end - start) * len(c) / total
        out.append((c, t, t + d))
        t += d
    return out


def shot_frames(shots, line_times, total):
    """Return per-shot (start, end) seconds; a shot spans from its first to its last line."""
    out = []
    for i, s in enumerate(shots):
        a = line_times[s["lines"][0]][0] if i else 0.0
        b = line_times[s["lines"][-1]][1] if i < len(shots) - 1 else total
        out.append((a, b))
    # close the tiny gaps between lines so shots butt up against each other
    for i in range(len(out) - 1):
        mid = (out[i][1] + out[i + 1][0]) / 2
        out[i] = (out[i][0], mid)
        out[i + 1] = (mid, out[i + 1][1])
    return out


def loudness_filter(wav, lufs):
    """Gain plus a limiter (peaks about -1.5 dB) that lands the narration on `lufs`.

    loudnorm alone stops short here: the voice's peaks leave it too little room.
    """
    gain = 0.0
    for _ in range(9):
        af = f"aresample=192000,volume={gain:.2f}dB,alimiter=limit=0.84:level=false,aresample=48000"
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", af + ",ebur128", "-f", "null", "-"],
                             capture_output=True, text=True, check=True).stderr
        gain += lufs - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    return af


def lerp(pair, p):
    return pair[0] + (pair[1] - pair[0]) * p


def synth(lines, voice_path, speed, gap, work):
    """Narrate each line with Piper; return (narration.wav, [(start, end), ...], total)."""
    from piper import PiperVoice, SynthesisConfig

    v = PiperVoice.load(str(voice_path))
    cfg = SynthesisConfig(length_scale=speed)
    chunks, rate = [], None
    for i, line in enumerate(lines):
        p = work / f"line{i}.wav"
        with wave.open(str(p), "wb") as wf:
            v.synthesize_wav(line, wf, syn_config=cfg)
        with wave.open(str(p), "rb") as r:
            rate = r.getframerate()
            chunks.append(r.readframes(r.getnframes()))
    silence = b"\x00\x00" * int(rate * gap)
    times, t, pcm = [], 0.0, b""
    for c in chunks:
        d = len(c) / 2 / rate
        times.append((t, t + d))
        pcm += c + silence
        t += d + gap
    out = work / "narration.wav"
    with wave.open(str(out), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(pcm)
    return out, times, t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--voices-dir", type=Path, default=Path(__file__).resolve().parent.parent / "piper_voices")
    ap.add_argument("--keep-work", type=Path, default=None)
    a = ap.parse_args()

    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

    spec = json.loads(a.spec.read_text())
    base = a.spec.parent
    work = a.keep_work or Path(tempfile.mkdtemp())
    work.mkdir(parents=True, exist_ok=True)
    voice = a.voices_dir / VOICES[spec.get("voice", "joe")]
    if not voice.exists():
        sys.exit(f"Voice model missing: {voice} (see pipeline/setup_tts_voices.sh)")

    wav, line_times, total = synth(spec["lines"], voice, spec.get("speed", 1.0), spec.get("gap", 0.25), work)
    windows = shot_frames(spec["shots"], line_times, total)

    caps = []
    if spec.get("captions", True):
        for text, (s, e) in zip(spec["lines"], line_times):
            caps += chunk_windows(caption_chunks(text), s, e)

    font_path = next((f for f in FONT_CANDIDATES if Path(f).exists()), None)

    def fit_font(d, text, max_w=820, size=76):
        """Largest font (down from `size`) whose outlined text fits inside max_w pixels."""
        if not font_path:
            return ImageFont.load_default()
        while size > 36:
            f = ImageFont.truetype(font_path, size, index=0)
            box = d.textbbox((0, 0), text, font=f, stroke_width=8)
            if box[2] - box[0] <= max_w:
                return f
            size -= 4
        return ImageFont.truetype(font_path, size, index=0)

    imgs = [Image.open((base / s["image"]).resolve()).convert("RGB") for s in spec["shots"]]

    def backdrop(img):
        """A dark, blurred 9:16 copy of the picture, behind a square one."""
        small = ImageOps.fit(img, (W // 8, H // 8)).filter(ImageFilter.GaussianBlur(6))
        return ImageEnhance.Brightness(small.resize((W, H), Image.BICUBIC)).enhance(0.35)

    backs = [backdrop(im) if s.get("square") else None for s, im in zip(spec["shots"], imgs)]

    def draw_caption(frame, text):
        d = ImageDraw.Draw(frame)
        text = text.upper()
        font = fit_font(d, text)
        box = d.textbbox((0, 0), text, font=font, stroke_width=8)
        x = (W - (box[2] - box[0])) // 2
        y = 1380  # lower third, clear of the Shorts UI at the very bottom
        d.text((x, y), text, font=font, fill="white", stroke_width=8, stroke_fill="black")

    def draw_heavy(frame, text):
        d = ImageDraw.Draw(frame)
        rows = text.upper().split("|")
        font = min((fit_font(d, r, max_w=880, size=156) for r in rows), key=lambda f: getattr(f, "size", 0))
        step = int(getattr(font, "size", 60) * 1.08)
        for i, row in enumerate(rows):
            box = d.textbbox((0, 0), row, font=font, stroke_width=12)
            x = (W - (box[2] - box[0])) // 2
            d.text((x, 1340 - step * (len(rows) - i)), row, font=font, fill=(255, 214, 10),
                   stroke_width=12, stroke_fill="black")

    af = loudness_filter(wav, spec["lufs"]) if "lufs" in spec else "volume=0.89"
    nframes = int(total * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-pix_fmt", "yuv420p", "-af", af, "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
         str(a.output)],
        stdin=subprocess.PIPE,
    )
    for n in range(nframes):
        t = n / FPS
        k = next((i for i, (s, e) in enumerate(windows) if s <= t < e), len(windows) - 1)
        s, e = windows[k]
        p = min(max((t - s) / max(e - s, 1e-6), 0.0), 1.0)
        sh, img = spec["shots"][k], imgs[k]
        iw, ih = img.size
        z = lerp(sh.get("zoom", [1, 1]), p)
        square = sh.get("square")
        th = W if square else H
        wh = ih / z
        ww = min(wh * W / th, iw)
        wh = ww * th / W
        cx = lerp(sh.get("cx", [0.5, 0.5]), p) * iw
        cy = lerp(sh.get("cy", [0.5, 0.5]), p) * ih
        x0 = min(max(cx - ww / 2, 0), iw - ww)
        y0 = min(max(cy - wh / 2, 0), ih - wh)
        frame = img.resize((W, th), Image.LANCZOS, box=(x0, y0, x0 + ww, y0 + wh))
        if square and sh.get("span"):
            left, right = (f * iw for f in sh["span"])
            inner = img.crop((round(left), 0, round(right), ih))
            inner = inner.resize((W, round(ih * W / inner.width)), Image.LANCZOS)
            frame = backs[k].copy()
            frame.paste(inner, (0, SQUARE_Y))
        elif square:
            frame, inner = backs[k].copy(), frame
            frame.paste(inner, (0, SQUARE_Y))
        if sh.get("label"):
            d = ImageDraw.Draw(frame)
            f = fit_font(d, sh["label"], size=40)
            box = d.textbbox((0, 0), sh["label"], font=f, stroke_width=4)
            d.text(((W - box[2] + box[0]) // 2, 210), sh["label"], font=f, fill="white", stroke_width=4, stroke_fill="black")
        if sh.get("heavy"):
            draw_heavy(frame, sh["heavy"])
        for text, cs, ce in caps:
            if cs <= t < ce:
                draw_caption(frame, text)
                break
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        sys.exit("ffmpeg failed")
    print(f"Wrote {a.output} ({total:.1f}s, {len(spec['shots'])} shots, {len(caps)} caption chunks)")


if __name__ == "__main__":
    main()
