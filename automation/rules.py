"""Hard rules from CLAUDE.md enforced in code. Pure functions, no network."""
import hashlib
import json
import re
import struct
from pathlib import Path

# Hard rule 2: made-for-kids is declared per channel, never defaulted.
MADE_FOR_KIDS = {"forgotten-and-found": "no", "sleepy-meadow-stories": "yes"}
# Hard rule 8: only these destinations. Add a channel only when Katie names it.
ALLOWED_INTEGRATIONS = {"cmvy6plen09q6nk0750rg2fha"}
AI_DISCLOSURE = re.compile(r"\bAI[- ](narration|generated|voice)", re.I)
HASHTAG = re.compile(r"(?<!\w)#\w+")
SOURCES = re.compile(r"\bsources?\b\s*:", re.I)
TITLE_MAX = {"forgotten-and-found": 70}   # long videos only; longer titles get cut off in search
THUMB_SIZE = (1280, 720)
THUMB_MAX_BYTES = 2 * 1024 * 1024         # YouTube's own limit
ADVICE = re.compile(r"\b(medical|legal|financial|investment) advice\b", re.I)


class RuleError(Exception):
    pass


def channel_of(post_path):
    return Path(post_path).resolve().parent.parent.name


def is_short(post_path):
    return Path(post_path).resolve().parent.name == "shorts"


def load_post(post_path):
    """Flatten a Postiz-format payload into the fields that matter."""
    raw = json.loads(Path(post_path).read_text())
    post = raw["posts"][0]
    s = post["settings"]
    return {
        "channel": channel_of(post_path),
        "integration": post["integration"]["id"],
        "title": s["title"],
        "description": post["value"][0]["content"],
        "privacy": s["type"],
        "made_for_kids": s["selfDeclaredMadeForKids"],
        "tags": [t["value"] for t in s.get("tags", [])],
        "short": is_short(post_path),
    }


def validate(p):
    """Return a list of violations (empty = ok)."""
    e = []
    ch = p["channel"]
    if ch not in MADE_FOR_KIDS:
        e.append(f"unknown channel '{ch}'")
    elif p["made_for_kids"] != MADE_FOR_KIDS[ch]:
        e.append(f"selfDeclaredMadeForKids must be '{MADE_FOR_KIDS[ch]}' for {ch}")
    if p["integration"] not in ALLOWED_INTEGRATIONS:
        e.append("destination channel not on the allow-list")
    if not AI_DISCLOSURE.search(p["description"]):
        e.append("description missing AI-disclosure line")
    if ch == "forgotten-and-found" and not SOURCES.search(p["description"]):
        e.append("history video must cite sources ('Sources:') in description")
    if ADVICE.search(p["description"]):
        e.append("description frames content as credentialed advice")
    if len(p["title"]) > 100:
        e.append("title over 100 chars")
    limit = TITLE_MAX.get(ch)
    if limit and not p.get("short") and len(p["title"]) > limit:
        e.append(f"title is {len(p['title'])} characters, {ch} long videos need {limit} or fewer")
    tags = HASHTAG.findall(p["description"])
    if not 3 <= len(tags) <= 15:
        e.append(f"need 3-15 hashtags in description, found {len(tags)}")
    if len(HASHTAG.findall(p["title"])) > 2:
        e.append("more than 2 hashtags in title")
    if len(",".join(p["tags"])) > 500:
        e.append("tags over 500 chars")
    if p["privacy"] not in ("public", "unlisted", "private"):
        e.append("bad privacy value")
    return e


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def picture_size(data):
    """(width, height, "JPEG"/"PNG") from the first bytes of a picture, or None."""
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        return (*struct.unpack(">II", data[16:24]), "PNG")
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker == 0xFF:      # padding
            i += 1
            continue
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h, "JPEG"
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    return None


def thumbnail_errors(path):
    """Problems with a thumbnail file (empty = ok)."""
    data = Path(path).read_bytes()
    info = picture_size(data)
    if not info:
        return ["thumbnail must be a real JPG or PNG"]
    e = []
    if info[:2] != THUMB_SIZE:
        e.append(f"thumbnail is {info[0]}x{info[1]}, needs {THUMB_SIZE[0]}x{THUMB_SIZE[1]}")
    if len(data) > THUMB_MAX_BYTES:
        e.append("thumbnail is over 2 MB")
    return e


def validate_thumbnail(p, thumb_path):
    """A long video never goes out without its own thumbnail. Shorts may skip it."""
    if thumb_path and Path(thumb_path).is_file():
        return thumbnail_errors(thumb_path)
    if p.get("short"):
        return []
    return ["no thumbnail. Make a 1280x720 JPG under 2 MB (CLAUDE.md, Packaging rules), check it with "
            "`python3 pipeline/preflight.py thumb thumbnail.jpg`, commit it to youtube-automation-media as "
            "staged/<tag>/thumbnail.jpg next to video.mp4, then dispatch publish.yml again. "
            "To check locally add `--thumb thumbnail.jpg`"]


def approval_hash(p, video_path, thumb_path=None):
    """Binds an approval to the exact title/description/privacy/kids/tags/video/thumbnail."""
    body = {k: p[k] for k in ("channel", "title", "description", "privacy", "made_for_kids", "tags")}
    body["video_sha256"] = file_sha256(video_path)
    if thumb_path and Path(thumb_path).is_file():
        body["thumbnail_sha256"] = file_sha256(thumb_path)
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
