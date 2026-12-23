#!/usr/bin/env python3
"""Build a 1920x1080 video from a shot list: every picture changes on the word it belongs to.

    python3 pipeline/assemble_shots.py SHOTS.json OUTPUT.mp4 [--only 1-20] [--jobs 8] [--draft]

Free and local: Pillow draws the frames, ffmpeg encodes. The basic shot format, and the rules a
shot list has to pass, are in shotlist.py. Extras a shot can use:

  "look": "photo" | "paint" | "none"   photo = old black-and-white pictures get one cool tone,
                                        paint = AI paintings pulled towards that tone (default: photo)
  "panel": {"x": 0.70, "w": 0.36}      for tall portraits: picture in a column centred at x, w wide,
                                        over a dark blurred copy of itself; words go beside it
  "text_at": "bl"|"tl"|"br"|"c"|"side" where the big words go (default bl; side = beside a panel)
  "text_in": 0.35                       seconds before the words appear
  "type": true                          the words type on letter by letter
  "caption": "Photo: Nome, 1907"        small line bottom right
  "label": "AI illustration"            small line top right
  "path": [[x,y],...], "draw": [0, 1]   a line that draws itself over a map (points from make_map.py)
  "highlight": [[x0, y0, x1, y1], ...]  marker strokes that sweep over lines on a page, one by one
  "fade": 0.6                           dissolve from the shot before
  "dim": 0.5                            darken the picture (1 = normal)
  "out": ["#ffffff", 0.8]               fade to a colour at the end of the shot
  "sway": [0.006, 1.1]                  picture swings: size as part of the frame, swings a second
"""
import argparse
import json
import math
import multiprocessing as mp
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlist  # noqa: E402

W, H, FPS = 1920, 1080, 30
FONTS = [("/System/Library/Fonts/Avenir Next Condensed.ttc", 8),   # heavy
         ("/System/Library/Fonts/Avenir Next Condensed.ttc", 0),
         ("/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf", 0),
         ("/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf", 0),
         ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 0)]
YELLOW, PAPER, NIGHT = (255, 211, 61), (244, 239, 228), (13, 20, 28)


def find_font():
    from PIL import ImageFont
    for path, index in FONTS:
        if Path(path).exists():
            try:
                ImageFont.truetype(path, 20, index=index)
                return path, index
            except OSError:
                continue
    sys.exit("No usable font found. Install fonts-dejavu (apt) or edit FONTS in assemble_shots.py")


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(c)


def tone_lut():
    """Black-and-white to one cool tone: deep navy shadows, warm paper highlights."""
    stops = [(0, (9, 14, 21)), (70, (52, 66, 78)), (140, (128, 141, 146)), (205, (205, 206, 198)), (255, (246, 241, 230))]
    lut = [[], [], []]
    for v in range(256):
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= v <= b:
                for ch in range(3):
                    lut[ch].append(int(ca[ch] + (cb[ch] - ca[ch]) * (v - a) / (b - a)))
                break
    return lut[0] + lut[1] + lut[2]


def grade(im, look):
    from PIL import Image
    if look == "none":
        return im.convert("RGB")
    toned = im.convert("L").convert("RGB").point(tone_lut())
    return toned if look == "photo" else Image.blend(im.convert("RGB"), toned, 0.30)


class Shot:
    """Draws any frame of one shot. Everything slow is done once, up front."""

    def __init__(self, s, base):
        from PIL import Image, ImageChops, ImageEnhance, ImageFilter
        self.s, self.dur = s, s["end"] - s["start"]
        panel = s.get("panel")
        self.box = (0, 0, W, H)
        if panel:
            pw = int(panel["w"] * W)
            x = int(panel["x"] * W - pw / 2)
            self.box = (x, 0, x + pw, H)
        self.a, self.b = s.get("from", [0.5, 0.5, 1.0]), s.get("to", s.get("from", [0.5, 0.5, 1.0]))
        bw, bh = self.box[2] - self.box[0], H
        if s.get("image"):
            im = Image.open(base / s["image"])
            im = grade(im, s.get("look", "photo"))
        else:
            im = Image.new("RGB", (W, H), rgb(s.get("color", NIGHT)))
        if "dim" in s:
            im = ImageEnhance.Brightness(im).enhance(s["dim"])
        self.back = None
        if panel:
            k = max(W / im.width, H / im.height)
            big = im.resize((int(im.width * k / 8) + 1, int(im.height * k / 8) + 1), Image.BOX)
            big = big.filter(ImageFilter.GaussianBlur(9)).resize((big.width * 8, big.height * 8), Image.BICUBIC)
            x, y = (big.width - W) // 2, (big.height - H) // 3
            self.back = ImageEnhance.Brightness(big.crop((x, y, x + W, y + H))).enhance(0.34)
        # shrink once with a good filter so the moving crop is close to 1:1, which keeps it sharp
        self.src = im.size
        zoom = max(self.a[2], self.b[2])
        crop = min(im.width, im.height * bw / bh) / zoom
        k = bw / crop
        if k < 0.98:
            im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
        self.im = im
        self.scale = im.width / self.src[0]
        vig = Image.radial_gradient("L").resize((W, H), Image.BICUBIC)
        self.vig = vig.point(lambda v: 255 - int(max(0, v - 120) * 0.62)).convert("RGB")
        self.chops = ImageChops
        self.draw_text_layers(Image)

    def draw_text_layers(self, Image):
        from PIL import ImageDraw, ImageFilter, ImageFont
        path, index = find_font()
        s, self.small, self.big = self.s, None, []
        if s.get("label") or s.get("caption"):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            f = ImageFont.truetype(path, 36, index=index)
            for text, xy, anchor in ((s.get("label"), (W - 48, 44), "rt"), (s.get("caption"), (W - 48, H - 42), "rb")):
                if text:   # a dark plate behind it, so it reads on white photos and book pages too
                    x0, y0, x1, y1 = d.textbbox(xy, text, font=f, anchor=anchor)
                    d.rounded_rectangle((x0 - 16, y0 - 12, x1 + 16, y1 + 12), 8, fill=(10, 16, 23, 170))
                    d.text(xy, text, font=f, fill=(244, 239, 228, 240), anchor=anchor)
            self.small = lay
        text = s.get("text")
        if not text:
            return
        where = s.get("text_at", "side" if s.get("panel") else "bl")
        room = W - 220
        if where == "side":
            left = (self.box[0] + self.box[2]) / 2 > W / 2
            room = (self.box[0] if left else W - self.box[2]) - 150
        size = s.get("text_size", 190 if where in ("c", "side") else 168)
        while size > 60:
            f = ImageFont.truetype(path, size, index=index)
            box = f.getbbox(text)
            if box[2] - box[0] <= room:
                break
            size -= 6
        tw, th = box[2] - box[0], box[3] - box[1]
        if where == "side":
            x = 90 if left else self.box[2] + 80
            y = H * 0.5 - th / 2
        elif where == "c":
            x, y = (W - tw) / 2, (H - th) / 2 - 10
        else:
            x = 100 if where[1] == "l" else W - 100 - tw
            y = 96 if where[0] == "t" else H - 118 - th
        steps = [text[:i] for i in range(1, len(text) + 1)] if s.get("type") else [text]
        for part in steps:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            sh = Image.new("L", (W, H), 0)
            ImageDraw.Draw(sh).text((x - box[0], y - box[1]), part, font=f, fill=235, stroke_width=10)
            sh = sh.filter(ImageFilter.GaussianBlur(16))
            lay.paste((8, 13, 19, 255), (0, 0), sh)
            d = ImageDraw.Draw(lay)
            d.text((x - box[0], y - box[1]), part, font=f, fill=PAPER + (255,), stroke_width=2, stroke_fill=(10, 16, 23, 255))
            if part == text and not s.get("plain"):
                d.rectangle((x + 2, y + th + 26, x + 2 + min(tw, 210), y + th + 36), fill=YELLOW + (255,))
            self.big.append(lay)

    def view(self, t):
        """Crop rectangle in the working image at time t."""
        p = min(max(t / self.dur, 0.0), 1.15)
        bw, bh = self.box[2] - self.box[0], H
        # zoom moves on a curve so a push feels even from start to end
        z = self.a[2] * (self.b[2] / self.a[2]) ** p
        cx, cy = (self.a[i] + (self.b[i] - self.a[i]) * p for i in (0, 1))
        w = min(self.im.width, self.im.height * bw / bh) / z
        h = w * bh / bw
        if self.s.get("sway"):
            size, rate = self.s["sway"]
            cx += size * math.sin(2 * math.pi * rate * t)
            cy += size * 1.5 * math.cos(2 * math.pi * rate * 0.8 * t)
        x = min(max(cx * self.im.width - w / 2, 0), max(self.im.width - w, 0))
        y = min(max(cy * self.im.height - h / 2, 0), max(self.im.height - h, 0))
        return x, y, w, h

    def frame(self, t):
        from PIL import Image, ImageDraw
        x, y, w, h = self.view(t)
        bw = self.box[2] - self.box[0]
        k = w / bw
        # PIL samples at pixel centres, so shift by half a pixel to keep slow moves smooth
        pic = self.im.transform((bw, H), Image.AFFINE, (k, 0, x, 0, h / H, y), Image.BICUBIC)
        if self.back is not None:
            out = self.back.copy()
            out.paste(pic, (self.box[0], 0))
        else:
            out = pic
        s = self.s
        if s.get("highlight") or s.get("path"):
            over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(over)

            def at(q):
                return ((q[0] * self.im.width - x) / k + self.box[0], (q[1] * self.im.height - y) / (h / H))
            if s.get("highlight"):
                for i, (x0, y0, x1, y1) in enumerate(s["highlight"]):
                    p = min(max((t - s.get("text_in", 0.5)) / 0.9 - i, 0), 1)
                    if p > 0:
                        d.rectangle(at((x0, y0)) + at((x0 + (x1 - x0) * p, y1)), fill=YELLOW + (105,))
            if s.get("path"):
                a, b = s.get("draw", [0, 1])
                p = min(max((t - 0.25) / max(self.dur * 0.72, 0.1), 0), 1)
                p = a + (b - a) * (1 - (1 - p) ** 2)
                pts = [at(q) for q in s["path"]]
                n = p * (len(pts) - 1)
                i = int(n)
                shown = pts[:i + 1]
                if i + 1 < len(pts):
                    f = n - i
                    shown.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
                if len(shown) > 1:
                    d.line(shown, fill=(10, 16, 23, 200), width=17, joint="curve")
                    d.line(shown, fill=YELLOW + (255,), width=9, joint="curve")
                ex, ey = shown[-1]
                d.ellipse((ex - 15, ey - 15, ex + 15, ey + 15), fill=YELLOW + (255,), outline=(10, 16, 23, 255), width=4)
            out.paste(over, (0, 0), over)
        out = self.chops.multiply(out, self.vig)
        if self.small:
            out.paste(self.small, (0, 0), self.small)
        if self.big:
            wait = s.get("text_in", 0.25)
            if s.get("type"):
                i = int((t - wait) * 15)
                if i >= 0:
                    lay = self.big[min(i, len(self.big) - 1)]
                    out.paste(lay, (0, 0), lay)
            else:
                p = min(max((t - wait) / 0.35, 0), 1)
                if p >= 1:
                    out.paste(self.big[0], (0, 0), self.big[0])
                elif p > 0:
                    out.paste(self.big[0], (0, 0), self.big[0].getchannel("A").point(lambda v: int(v * p)))
        if s.get("out"):
            colour, secs = s["out"]
            p = min(max((t - (self.dur - secs)) / secs, 0), 1)
            if p > 0:
                out = Image.blend(out, Image.new("RGB", (W, H), rgb(colour)), p)
        return out


def render(job):
    """Draw one shot to its own clip. Frame counts come from the global clock, so nothing drifts."""
    from PIL import Image
    n, s, prev, base, out, draft = job
    first, last = round(s["start"] * FPS), round(s["end"] * FPS)
    shot = Shot(s, base)
    before = Shot(prev, base) if prev and s.get("fade") else None
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264",
         "-preset", "ultrafast" if draft else "medium", "-crf", "24" if draft else "18", "-g", "60",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
         "-threads", "2", str(out)], stdin=subprocess.PIPE)
    for f in range(first, last):
        t = f / FPS - s["start"]
        im = shot.frame(t)
        if before and t < s["fade"]:
            im = Image.blend(before.frame(before.dur + t), im, max(t, 0) / s["fade"])
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError(f"ffmpeg failed on shot {n}")
    return n, last - first


def mix_audio(spec, base, total, out):
    """Voice at normal level, music about 20 dB under it and ducked, then -14 LUFS for YouTube."""
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(base / spec["narration"])]
    voice = "[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=160,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,pan=stereo|c0=c0|c1=c0,apad"
    if spec.get("music"):
        cmd += ["-i", str(base / spec["music"])]
        level = spec.get("music_db", 0)
        graph = (voice + ",asplit=2[v][key];[1:a]aresample=48000,loudnorm=I=-33:TP=-8:LRA=14,aresample=48000,"
                 f"volume={level}dB,apad[m];[m][key]sidechaincompress=threshold=0.03:ratio=2.2:attack=120:release=900[duck];"
                 "[v][duck]amix=inputs=2:duration=first:normalize=0[a]")
    else:
        graph = voice + "[a]"
    raw = Path(out).with_suffix(".raw.wav")
    subprocess.run(cmd + ["-filter_complex", graph, "-map", "[a]", "-t", f"{total:.3f}", "-ar", "48000", str(raw)], check=True)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af",
                    f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                    f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
                    f"afade=t=out:st={total - 1.5:.3f}:d=1.5", "-ar", "48000", str(out)], check=True)
    raw.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--only", help="render just these shots, e.g. 5 or 12-20 (silent test clip)")
    ap.add_argument("--jobs", type=int, default=max(1, (mp.cpu_count() or 2) - 2))
    ap.add_argument("--draft", action="store_true", help="faster, rougher encode")
    ap.add_argument("--max-mb", type=float, default=95, help="keep the file under this (GitHub stops at 100)")
    ap.add_argument("--work", type=Path, help="keep the clips here")
    a = ap.parse_args()

    spec, base = json.loads(a.spec.read_text()), a.spec.resolve().parent
    timings = json.loads((base / spec["timings"]).read_text())
    problems = shotlist.check(spec, timings)
    if problems and not a.draft:
        sys.exit("Shot list needs fixing first:\n- " + "\n- ".join(problems))
    shots, total = shotlist.resolve(spec, timings)
    work = a.work or Path(tempfile.mkdtemp())
    work.mkdir(parents=True, exist_ok=True)
    pick = range(1, len(shots) + 1)
    if a.only:
        lo, _, hi = a.only.partition("-")
        pick = range(int(lo), int(hi or lo) + 1)
    jobs = [(n, shots[n - 1], shots[n - 2] if n > 1 else None, base, work / f"shot{n:03d}.mp4", a.draft) for n in pick]
    audio = work / "mix.wav"
    sound = threading.Thread(target=mix_audio, args=(spec, base, total, audio))
    if not a.only:
        sound.start()
    with mp.get_context("spawn").Pool(min(a.jobs, len(jobs))) as pool:
        for n, frames in pool.imap_unordered(render, sorted(jobs, key=lambda j: j[1]["start"] - j[1]["end"])):
            print(f"shot {n}: {frames} frames", flush=True)
    listing = work / "list.txt"
    listing.write_text("".join(f"file '{j[4].resolve()}'\n" for j in jobs))
    join = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing)]
    if a.only:
        subprocess.run(join + ["-c", "copy", str(a.output)], check=True)
        print(f"Wrote {a.output} (test clip, no sound)")
        return
    sound.join()
    if not audio.exists():
        sys.exit("The sound mix failed; see the ffmpeg error above.")
    tail = ["-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart"]
    maps = ["-map", "0:v", "-map", "1:a"]
    subprocess.run(join + ["-i", str(audio)] + maps + ["-c:v", "copy"] + tail + [str(a.output)], check=True)
    size = a.output.stat().st_size / 1e6
    if size > a.max_mb and not a.draft:
        rate = int((a.max_mb * 0.97 * 8000 / total) - 192)
        log = str(work / "pass")
        two = ["-c:v", "libx264", "-preset", "slow", "-b:v", f"{rate}k", "-maxrate", f"{rate * 4}k", "-bufsize", f"{rate * 8}k",
               "-passlogfile", log]
        subprocess.run(join + ["-map", "0:v"] + two + ["-pass", "1", "-f", "null", "/dev/null"], check=True)
        subprocess.run(join + ["-i", str(audio)] + maps + two + ["-pass", "2"] + tail + [str(a.output)], check=True)
        size = a.output.stat().st_size / 1e6
    print(f"Wrote {a.output} ({int(total // 60)}:{total % 60:04.1f}, {len(shots)} shots, {size:.0f} MB)")


if __name__ == "__main__":
    main()
