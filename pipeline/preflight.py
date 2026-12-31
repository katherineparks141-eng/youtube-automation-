#!/usr/bin/env python3
"""Check a video against the packaging rules before it is staged. Changes nothing.

    preflight.py length CHANNEL timings.json          run right after the narration, before pictures
    preflight.py shots  SHOTS.json                    shot length, picture size, words, labels
    preflight.py thumb  thumbnail.jpg                 1280x720, under 2 MB, JPG or PNG
    preflight.py video  video.mp4                     size, sound and black stretches only (compilations)
    preflight.py net                                  which outside sites this computer can reach
    preflight.py final  SHOTS.json video.mp4 thumbnail.jpg    all of it plus the finished file

Exit code 0 = ok, 2 = something to fix (each problem is printed).
"""
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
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


SITES = {
    "Wikimedia photos": "https://upload.wikimedia.org/robots.txt",
    "Wikimedia Commons": "https://commons.wikimedia.org/robots.txt",
    "Library of Congress": "https://www.loc.gov/robots.txt",
    "Internet Archive": "https://archive.org/robots.txt",
    "YouTube (yt-dlp)": "https://www.youtube.com/robots.txt",
    "Higgsfield picture files": "https://d8j0ntlcm91z4.cloudfront.net/",
    "map data": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/VERSION",
}


def reach(url, opener=urllib.request.urlopen):
    """None if the site answers. A cloud sandbox that blocks a site refuses the tunnel instead."""
    try:
        opener(urllib.request.Request(url, headers={"User-Agent": "preflight-net/1.0"}), timeout=10).close()
    except urllib.error.HTTPError:
        return None         # the site itself answered, even if it said no
    except OSError as e:
        return str(getattr(e, "reason", e))
    return None


def check_net(opener=urllib.request.urlopen):
    with ThreadPoolExecutor(len(SITES)) as pool:
        found = dict(zip(SITES, pool.map(lambda u: reach(u, opener), SITES.values())))
    for name, why in found.items():
        print(f"{'blocked' if why else 'ok':8}{name}{': ' + why if why else ''}")
    return [f"can't reach {n}" for n, why in found.items() if why]


def main(argv):
    if len(argv) < 2 and argv != ["net"]:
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
    elif cmd == "net":
        bad = check_net()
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
