"""Shot list rules and timing, shared by assemble_shots.py and preflight.py. Stdlib only.

A shot list is a JSON file:
{
  "channel": "forgotten-and-found",        # or sleepy-meadow-stories; picks the limits below
  "timings": "timings.json",               # from generate_narration.py --timings
  "narration": "narration.wav",
  "music": "score.wav",                    # optional, from make_score.py
  "tail": 4.0,                             # seconds held after the last word
  "shots": [
    {"cue": "In August of 1923",           # first words spoken when this picture appears
     "image": "pic/ship.jpg",              # or "color": "#0d141c" for a plain card
     "from": [0.5, 0.5, 1.0],              # crop centre x, y (0-1) and zoom at the start
     "to":   [0.6, 0.5, 1.15],             # ... and at the end. zoom 1 = the widest 16:9 crop
     "text": "AUGUST 1923",                # big words, 4 at most
     "label": "AI illustration"}           # small corner label; required for AI pictures of history
  ]
}
See assemble_shots.py for the optional extras (panel, path, highlight, fade ...).
"""
import re

LIMITS = {
    # length in seconds, average shot (counted from avg_from seconds on) and longest shot, pictures in the first 30 s
    "forgotten-and-found": {"min_len": 480, "max_len": 840, "avg_shot": 10.0, "avg_from": 30, "max_shot": 20.0, "first30": 8},
    "sleepy-meadow-stories": {"min_len": 480, "max_len": 780, "avg_shot": 15.0, "max_shot": 20.0, "first30": 2},
}
MIN_CROP_W = 1280      # real pixels across the frame; under this a full-screen picture looks soft
MAX_TEXT_WORDS = 4
LEAD = 0.10            # the picture lands just before the word


def norm(s):
    return re.sub(r"[^\w$]+", " ", s.lower()).strip()


def cue_time(cue, timings, after=0.0):
    """When `cue` is spoken. Sentence starts are exact; inside a sentence it is by position."""
    want = norm(cue)
    for s in timings["sentences"]:
        if s["end"] <= after:
            continue
        text = norm(s["text"])
        at = (" " + text + " ").find(" " + want + " ")
        if at < 0 and want.startswith(text + " "):
            at = 0
        if at < 0:
            continue
        t = s["start"] + (s["end"] - s["start"]) * at / max(len(text), 1)
        if t >= after - 1e-6:
            return t
    raise ValueError(f"cue not found after {after:.1f}s: {cue!r}")


def resolve(spec, timings):
    """Return the shots with exact start and end seconds; raises if a cue is missing."""
    total = timings["total"] + spec.get("tail", 0.0)
    shots, after = [], 0.0
    for i, s in enumerate(spec["shots"]):
        t = s["start"] if "start" in s else cue_time(s["cue"], timings, after)
        after = t
        shots.append({**s, "start": 0.0 if i == 0 else max(t - (0 if "start" in s else LEAD), 0.0)})
    for a, b in zip(shots, shots[1:] + [{"start": total}]):
        a["end"] = b["start"]
        if a["end"] - a["start"] < 0.4:
            raise ValueError(f"shot is under 0.4 s: {a.get('cue') or a['start']}")
    return shots, total


def crop_width(size, zoom, aspect=16 / 9):
    """Real source pixels across the frame at this zoom."""
    w, h = size
    return min(w, h * aspect) / zoom


def check(spec, timings, image_size=None):
    """Return a list of problems (empty = ok). image_size(path) -> (w, h), or None to skip."""
    bad = []
    lim = LIMITS[spec["channel"]]
    shots, total = resolve(spec, timings)
    if total < lim["min_len"]:
        bad.append(f"video is {total / 60:.1f} min, needs {lim['min_len'] / 60:.0f}+; add story, not silence")
    if total > lim["max_len"]:
        bad.append(f"video is {total / 60:.1f} min, over {lim['max_len'] / 60:.0f}")
    start = lim.get("avg_from", 0)
    late = [s for s in shots if s["start"] >= start]
    avg = (total - late[0]["start"]) / len(late) if late else total
    if round(avg, 1) > lim["avg_shot"]:
        after = f" after the first {start} s" if start else ""
        bad.append(f"a new picture every {avg:.1f} s on average{after}, needs {lim['avg_shot']:.0f} or less")
    early = sum(1 for s in shots if s["start"] < 30)
    if early < lim["first30"]:
        bad.append(f"{early} pictures in the first 30 s, needs {lim['first30']}+")
    for n, s in enumerate(shots, 1):
        length = s["end"] - s["start"]
        if length > lim["max_shot"]:
            bad.append(f"shot {n} holds {length:.1f} s, over {lim['max_shot']:.0f}")
        if len(s.get("text", "").split()) > MAX_TEXT_WORDS:
            bad.append(f"shot {n} has more than {MAX_TEXT_WORDS} words on screen: {s['text']}")
        if s.get("ai") and spec["channel"] == "forgotten-and-found" and "illustration" not in s.get("label", "").lower():
            bad.append(f"shot {n} is an AI picture with no 'AI illustration' label")
        if min(s.get(k, [0.5, 0.5, 1.0])[2] for k in ("from", "to")) < 1:
            bad.append(f"shot {n} zooms out past the edge of the picture (zoom under 1 leaves black bars)")
        if s.get("image") and image_size and not s.get("small_ok"):
            size = image_size(s["image"])
            panel = s.get("panel")
            aspect = panel["w"] * 16 / 9 if panel else 16 / 9
            need = MIN_CROP_W * (panel["w"] if panel else 1)
            got = min(crop_width(size, s.get(k, [0.5, 0.5, 1.0])[2], aspect) for k in ("from", "to"))
            if got < need - 1:
                bad.append(f"shot {n} is too soft: {got:.0f} real pixels across, needs {need:.0f} ({s['image']})")
    return bad

