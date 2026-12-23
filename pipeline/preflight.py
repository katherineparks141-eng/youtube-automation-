#!/usr/bin/env python3
"""Check a video against the packaging rules before it is staged. Changes nothing.

    preflight.py length CHANNEL timings.json          run right after the narration, before pictures
    preflight.py shots  SHOTS.json                    shot length, picture size, words, labels
    preflight.py thumb  thumbnail.jpg                 1280x720, under 2 MB, JPG or PNG
    preflight.py video  video.mp4                     size, sound and black stretches only (compilations)
    preflight.py final  SHOTS.json video.mp4 thumbnail.jpg    all of it plus the finished file

Exit code 0 = ok, 2 = something to fix (each problem is printed).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import shotlist  # noqa: E402
from automation import rules  # noqa: E402


def image_size(path):
    from PIL import Image
    with Image.open(path) as im:
        return im.size


def check_shots(spec_path):
    spec = json.loads(Path(spec_path).read_text())
    base = Path(spec_path).parent
    timings = json.loads((base / spec["timings"]).read_text())
    return shotlist.check(spec, timings, lambda p: image_size(base / p)), spec, timings


def check_thumb(path):
    if not Path(path).exists():
        return ["no thumbnail file"]
    return rules.thumbnail_errors(path)


def check_video(path, want_len=None):
    """Size, length, sound level and black/frozen stretches of the finished file."""
    bad = []
    info = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
         "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    if (v.get("width"), v.get("height")) != (1920, 1080):
        bad.append(f"video is {v.get('width')}x{v.get('height')}, needs 1920x1080")
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        bad.append("video has no sound")
        return bad
    if want_len and abs(float(info["format"]["duration"]) - want_len) > 0.5:
        bad.append(f"video is {float(info['format']['duration']):.1f} s, shot list says {want_len:.1f}")
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", "blackdetect=d=3.5:pix_th=0.06",
                          "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    if not -16.5 <= lufs <= -12.5:
        bad.append(f"loudness is {lufs} LUFS, wants about -14")
    if peak > -0.5:
        bad.append(f"sound peaks at {peak} dB, needs -0.5 or lower")
    bad += [f"black screen from {a} s to {b} s" for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)]
    print(f"length {float(info['format']['duration']):.1f} s, {lufs} LUFS, peak {peak} dB, "
          f"{Path(path).stat().st_size / 1e6:.0f} MB")
    return bad


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd, args = argv[0], argv[1:]
    if cmd == "length":
        lim = shotlist.LIMITS[args[0]]
        total = json.loads(Path(args[1]).read_text())["total"]
        print(f"narration is {int(total // 60)}:{total % 60:04.1f}")
        bad = [] if total >= lim["min_len"] else [
            f"too short: needs {lim['min_len'] // 60}:00 or more. Add story to the script, not silence, and run it again"]
        if total > lim["max_len"]:
            bad.append(f"too long: {lim['max_len'] // 60}:00 at most")
    elif cmd == "shots":
        bad, spec, _ = check_shots(args[0])
        print(f"{len(spec['shots'])} shots")
    elif cmd == "thumb":
        bad = check_thumb(args[0])
    elif cmd == "video":
        bad = check_video(args[0])
    elif cmd == "final":
        bad, spec, timings = check_shots(args[0])
        bad += check_video(args[1], timings["total"] + spec.get("tail", 0.0))
        bad += check_thumb(args[2])
    else:
        sys.exit(__doc__)
    for b in bad:
        print("FIX:", b)
    print("NOT READY" if bad else "OK")
    return 2 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
