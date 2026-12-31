#!/usr/bin/env python3
"""Check a video against the packaging rules before it is staged. Changes nothing.

    preflight.py idea   CARD.json                     run first, before anything is made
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
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import shotlist  # noqa: E402
from automation import rules  # noqa: E402


THUMB_WORDS = {"sleepy-meadow-stories": 5}   # the story's name (Katie, 2026-12-31); 4 everywhere else
JOBS = ("REACH", "TRUST", "ACTION")
PROOF_MAX_AGE = 60      # days; older outside proof is a warning
PROOF_MIN_TIMES = 2     # outside views against that channel's usual views
PROOF_SMALL_VIEWS = 10000   # our judgment: under this, 2x a tiny channel's usual proves little (warning)


def our_ids():
    data = json.loads((HERE.parent / "data" / "youtube-analytics.json").read_text())
    return {v["videoId"] for v in data.get("perVideo", []) if v.get("videoId")}


def words(text):
    return re.findall(r"[a-z0-9']+", str(text).lower().replace(",", ""))


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def check_idea(card, today=None):
    """Problems and warnings for an idea card (docs/idea-card.example.json)."""
    bad, warn = [], []
    today = today or date.today()
    channel, fmt = card.get("channel"), card.get("format")
    if channel not in shotlist.LIMITS:
        bad.append(f"channel must be one of: {', '.join(shotlist.LIMITS)}")
    if fmt not in ("long", "short"):
        bad.append('format must be "long" or "short"')

    source = card.get("source") or {}
    tag, numbers = source.get("tag"), source.get("numbers") or {}
    proof = source.get("proof") or []
    proof = " ".join(map(str, proof if isinstance(proof, list) else [proof])).strip()
    if tag not in ("RESEARCH", "KATIE", "PROVEN"):
        bad.append("no source tag: RESEARCH, KATIE or PROVEN")
    if not proof:
        bad.append("no proof: give the link(s), or which idea or post")
    if tag == "RESEARCH":
        if not re.search(r"https?://\S+", proof):
            bad.append("RESEARCH needs a link")
        views, usual = numbers.get("outside_views"), numbers.get("channel_usual_views")
        if not is_number(views) or views <= 0:
            bad.append("RESEARCH needs the outside video's views")
        if not is_number(usual) or usual <= 0:
            bad.append("RESEARCH needs that channel's usual views")
        if is_number(views) and is_number(usual) and usual > 0 and views < PROOF_MIN_TIMES * usual:
            bad.append(f"proof is under {PROOF_MIN_TIMES}x the channel's usual views ({views} against {usual})")
        if is_number(views) and 0 < views < PROOF_SMALL_VIEWS:
            warn.append(f"weak proof: only {views:,} views, under {PROOF_SMALL_VIEWS:,}. Look for a bigger one")
        try:
            age = (today - date.fromisoformat(str(numbers.get("date")))).days
            if age > PROOF_MAX_AGE:
                warn.append(f"proof is {age} days old, over {PROOF_MAX_AGE}: look for something newer")
        except ValueError:
            bad.append("RESEARCH needs the outside video's date (YYYY-MM-DD)")
    if tag == "PROVEN":
        linked = re.search(r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|shorts/))[\w-]{11}(?![\w-])", proof)
        if not linked and not our_ids() & set(re.findall(r"[\w-]+", proof)):
            bad.append("PROVEN needs our video link, or a video id listed in data/youtube-analytics.json")
        if not is_number(numbers.get("our_views")):
            bad.append("PROVEN needs our views")

    if card.get("job") not in JOBS:
        bad.append(f"job must be one of: {', '.join(JOBS)}")
    for key, what in (("who", "who it's for"), ("why_stop", "why they stop"), ("what_next", "what they do next"),
                      ("already_made_check", "the already-made check")):
        if not str(card.get(key) or "").strip():
            bad.append(f"missing {key}: {what}")
    if card.get("stop") != "yes":
        bad.append('stop must be exactly "yes": would a stranger stop for this? "maybe" is no')

    title = str(card.get("title") or "").strip()
    limit = rules.TITLE_MAX
    if not title:
        bad.append("missing title")
    if len(title) > limit:
        bad.append(f"title is {len(title)} characters, {limit} or fewer")
    elif channel == "forgotten-and-found" and fmt == "long" and len(title) > rules.TITLE_HOOK:
        warn.append(f'phones may cut the title. The hook must be in: "{title[:rules.TITLE_HOOK]}"')
    if channel == "sleepy-meadow-stories" and title.lower().startswith("the bunny who"):
        bad.append('title starts "The Bunny Who": name the animal, the want or the season another way')
    if channel == "forgotten-and-found" and ":" in title and len(title.split(":")[0].split()) <= 6:
        bad.append("title is a topic name plus colon: use people, a number and an outcome")

    thumb = card.get("thumbnail") or {}
    if not str(thumb.get("subject") or "").strip():
        bad.append("missing thumbnail subject")
    on_thumb = words(thumb.get("words") or "")
    if not on_thumb:
        bad.append("missing thumbnail words")
    elif len(on_thumb) > (most := THUMB_WORDS.get(channel, shotlist.MAX_TEXT_WORDS)):
        bad.append(f"thumbnail has {len(on_thumb)} words, {most} at most")
    elif channel == "sleepy-meadow-stories":
        if not set(on_thumb) & set(words(title)):
            warn.append("thumbnail words should be the story's name, as in the title")
    elif set(on_thumb) <= set(words(title)):
        bad.append("thumbnail words only repeat the title: add a new fact or feeling")

    opening = str(card.get("first_30_seconds") or "").split()
    if not opening:
        bad.append("first_30_seconds is empty")
    elif len(opening) > 100:
        bad.append(f"first_30_seconds is {len(opening)} words, 100 at most")
    return bad, warn


def card_errors(post_path, p):
    """No idea card that passes check_idea, no publish (Katie, 2026-12-31). Empty = ok.

    The card is <NN>-<slug>-idea.json with the payload's number: in scripts/ for a long video, in shorts/ for a Short.
    """
    post = Path(post_path).resolve()
    number = post.name.split("-")[0]
    folder = post.parent if p.get("short") else post.parent.parent / "scripts"
    cards = sorted(folder.glob(f"{number}-*-idea.json"))
    where = f"channels/{p['channel']}/{folder.name}/{number}-<slug>-idea.json"
    if len(cards) != 1:
        return [f"{'no idea card' if not cards else 'more than one idea card'}: needs exactly one {where} "
                "(docs/idea-card.example.json) that passes `python3 pipeline/preflight.py idea`"]
    try:
        card = json.loads(cards[0].read_text())
        bad, _ = check_idea(card)
    except (ValueError, AttributeError, TypeError) as e:
        return [f"idea card {cards[0].name} can't be read: {e}"]
    if card.get("channel") != p["channel"]:
        bad.append("it is for another channel")
    if card.get("format") != ("short" if p.get("short") else "long"):
        bad.append("its format doesn't match this video")
    if str(card.get("title") or "").strip() != p["title"].strip():
        bad.append("its title isn't the title being published: update the card and check it again")
    return [f"idea card {cards[0].name}: {b}" for b in bad]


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


SILENCE_DB, SILENCE_S = -50, 1.0


def silent_stretches(log, duration):
    """Stretches of silence from ffmpeg's silencedetect, not counting the last second of the file."""
    starts = [max(float(x), 0.0) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", log)]
    ends += [duration] * (len(starts) - len(ends))
    return [(a, b) for a, b in zip(starts, ends) if min(b, duration - 1.0) - a >= SILENCE_S]


def check_video(path, want_len=None):
    """Size, length, sound level, silent and black stretches of the finished file."""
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
                          "-af", f"silencedetect=noise={SILENCE_DB}dB:d={SILENCE_S},ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    if not -16.5 <= lufs <= -12.5:
        bad.append(f"loudness is {lufs} LUFS, wants about -14")
    if peak > -0.5:
        bad.append(f"sound peaks at {peak} dB, needs -0.5 or lower")
    bad += [f"silence from {a:.1f} s to {b:.1f} s: music or wind must carry on"
            for a, b in silent_stretches(log, float(info["format"]["duration"]))]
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
    if cmd == "idea":
        bad, warn = check_idea(json.loads(Path(args[0]).read_text()))
        for w in warn:
            print("WARNING:", w)
    elif cmd == "length":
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
