#!/usr/bin/env python3
"""Approval-gated publisher.

  publish.py check   POST VIDEO --thumb T             validate + print approval summary/hash
  publish.py publish POST VIDEO --thumb T --hash H    re-validate, require hash match, upload,
                                                      set the thumbnail, verify
A long video with no thumbnail is refused. A Short may leave --thumb out.
Any video with no idea card that passes `preflight.py idea` is refused (Katie, 2026-12-31).

Exit codes: 0 ok, 2 rule violation, 3 hash mismatch (content changed after approval),
75 quota exhausted (retry next day), 76 needs a human, 1 other failure.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

from automation import rules, youtube
from pipeline.preflight import card_errors


def summary(p, video, h, thumb=None):
    pic = "none (Short)"
    if thumb:
        w, ht, kind = rules.picture_size(Path(thumb).read_bytes())
        pic = f"{w}x{ht} {kind}, sha256 {rules.file_sha256(thumb)}"
    return (f"channel: {p['channel']}\ntitle: {p['title']}\nprivacy: {p['privacy']}\n"
            f"madeForKids: {p['made_for_kids']}\ntags: {', '.join(p['tags'])}\n"
            f"video sha256: {rules.file_sha256(video)}\nthumbnail: {pic}\n--- description ---\n{p['description']}\n"
            f"--- approval hash ---\n{h}")


def write_result(post_path, p, result):
    """Record what actually went live so the routine and analytics can read it (no guessing)."""
    from datetime import datetime, timezone
    out = Path(post_path).with_suffix("").as_posix() + ".result.json"
    rec = {"channel": p["channel"], "title": p["title"], "privacy": p["privacy"],
           "publishedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), **result}
    Path(out).write_text(json.dumps(rec, indent=2) + "\n")


def thumb_of(a):
    """The thumbnail path if that file is really there, else None."""
    return a.thumb if a.thumb and Path(a.thumb).is_file() else None


def put_thumbnail(vid, thumb, token):
    """Returns "set" or the reason it failed. The video is already live here, so never raise."""
    for attempt in range(4):
        try:
            youtube.set_thumbnail(vid, thumb, token)
            return "set"
        except youtube.YouTubeError as e:
            print(f"thumbnail failed ({e.kind}): {e}", file=sys.stderr)
            # a brand-new video can be "not found" for a few seconds
            if attempt == 3 or (e.kind != "retry" and e.reason not in ("videoNotFound", "notFound")):
                return f"failed: {e.reason}"
        except Exception as e:  # network trouble must not hide that the video went live
            print(f"thumbnail failed: {e}", file=sys.stderr)
            if attempt == 3:
                return f"failed: {type(e).__name__}"
        time.sleep(10 * 2 ** attempt)


def cmd_check(a):
    p, thumb = rules.load_post(a.post), thumb_of(a)
    errs = rules.validate(p) + rules.validate_thumbnail(p, thumb) + card_errors(a.post, p)
    if errs:
        print("RULE VIOLATIONS:\n- " + "\n- ".join(errs), file=sys.stderr)
        return 2
    print(summary(p, a.video, rules.approval_hash(p, a.video, thumb), thumb))
    return 0


def cmd_publish(a):
    p, thumb = rules.load_post(a.post), thumb_of(a)
    errs = rules.validate(p) + rules.validate_thumbnail(p, thumb) + card_errors(a.post, p)
    if errs:
        print("RULE VIOLATIONS:\n- " + "\n- ".join(errs), file=sys.stderr)
        return 2
    if rules.approval_hash(p, a.video, thumb) != a.hash:
        print("content changed since approval; refusing to publish", file=sys.stderr)
        return 3
    token = youtube.access_token()
    for attempt in range(4):
        try:
            vid = youtube.upload(p, a.video, token)
            break
        except youtube.YouTubeError as e:
            print(f"upload failed ({e.kind}): {e}", file=sys.stderr)
            if e.kind == "defer":
                return 75
            if e.kind == "human":
                return 76
            if e.kind != "retry" or attempt == 3:
                return 1
            time.sleep(30 * 2 ** attempt)
    pic = put_thumbnail(vid, thumb, token) if thumb else "none"
    st = youtube.verify(vid, p, token)
    result = {"videoId": vid, "url": f"https://youtu.be/{vid}", "privacy": st["privacyStatus"],
              "uploadStatus": st.get("uploadStatus"), "thumbnail": pic}
    print(json.dumps(result))
    write_result(a.post, p, result)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"video_id={vid}\nthumbnail={pic}\n")
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "publish"):
        s = sub.add_parser(name)
        s.add_argument("post")
        s.add_argument("video")
        s.add_argument("--thumb", help="1280x720 JPG or PNG; required for long videos")
    sub.choices["publish"].add_argument("--hash", required=True)
    a = ap.parse_args()
    sys.exit({"check": cmd_check, "publish": cmd_publish}[a.cmd](a))


if __name__ == "__main__":
    main()
