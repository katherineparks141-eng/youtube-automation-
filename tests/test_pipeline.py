import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import generate_narration  # noqa: E402
import shotlist  # noqa: E402
from automation import analytics  # noqa: E402

TIMES = {"total": 500.0, "sentences": [
    {"text": f"Sentence number {n} is here.", "start": n * 5.0, "end": n * 5.0 + 4.5} for n in range(100)]}


def spec(n=100, **extra):
    shots = [{"cue": f"Sentence number {i} is", "color": "#000000"} for i in range(0, 100, 100 // n)]
    return {"channel": "forgotten-and-found", "timings": "", "narration": "", "shots": shots, **extra}


class Shots(unittest.TestCase):
    def test_good_list_passes_and_covers_everything(self):
        s, total = shotlist.resolve(spec(), TIMES)
        self.assertEqual((s[0]["start"], s[-1]["end"], total), (0.0, 500.0, 500.0))
        for a, b in zip(s, s[1:]):
            self.assertEqual(a["end"], b["start"])

    def test_first_30_seconds(self):
        self.assertTrue(any("first 30 s" in b for b in shotlist.check(spec(), TIMES)))   # 6, needs 8

    def test_slow_pictures_flagged_for_history_not_bedtime(self):
        slow = spec(50)
        self.assertTrue(any("every 10.0 s" in b for b in shotlist.check(slow, TIMES)))
        self.assertEqual(shotlist.check({**slow, "channel": "sleepy-meadow-stories"}, TIMES), [])

    def test_too_short_says_add_story(self):
        short = {"total": 100.0, "sentences": TIMES["sentences"][:20]}
        s = spec(); s["shots"] = s["shots"][:20]
        self.assertTrue(any("add story" in b for b in shotlist.check(s, short)))

    def bad_shot(self, size=(1920, 1080), **shot):
        s = spec(); s["shots"][3].update(shot)
        return "; ".join(b for b in shotlist.check(s, TIMES, lambda p: size) if "shot 4" in b)

    def test_words_labels_size_and_edges(self):
        self.assertEqual(self.bad_shot(image="a.jpg", text="FOUR WORDS IS FINE"), "")
        self.assertIn("more than 4 words", self.bad_shot(text="THIS ONE HAS FIVE WORDS"))
        self.assertIn("no 'AI illustration' label", self.bad_shot(image="a.jpg", ai=True))
        self.assertEqual(self.bad_shot(image="a.jpg", ai=True, label="AI illustration"), "")
        self.assertIn("too soft", self.bad_shot(image="a.jpg", size=(198, 112)))
        self.assertIn("too soft", self.bad_shot(image="a.jpg", to=[.5, .5, 1.6]))
        self.assertIn("black bars", self.bad_shot(image="a.jpg", to=[.5, .5, .9]))

    def test_cues_go_forward(self):
        s = spec(); s["shots"][5]["cue"] = "Sentence number 2 is"
        with self.assertRaises(ValueError):
            shotlist.resolve(s, TIMES)


class Script(unittest.TestCase):
    def test_parse(self):
        ev = generate_narration.parse_script("## One\nFirst line. Second line.\n\nNew part.\n[pause 1.5]\nEnd.")
        text = json.dumps(ev)
        for want in ("One", "First line.", "Second line.", "New part.", "1.5", "End."):
            self.assertIn(want, text)
        self.assertNotIn("##", text)
        self.assertNotIn("[pause", text)


class Published(unittest.TestCase):
    def test_counts_shorts_and_older_once(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for path, vid in (("posts/04-a", "A"), ("shorts/01-b", "B"), ("posts/05-c", "OLD")):
                f = root / f"channels/x/{path}-payload.result.json"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(json.dumps({"videoId": vid, "title": vid, "channel": "x", "privacy": "public"}))
            (root / "data").mkdir()
            (root / "data/older-videos.json").write_text(json.dumps({"videos": [{"videoId": "OLD", "title": "o", "channel": "x", "privacy": "public"}]}))
            got = [(v["videoId"], v["format"]) for v in analytics.published(root)]
        self.assertEqual(sorted(got), [("A", "long"), ("B", "short"), ("OLD", "long")])

    def test_real_repo_has_no_duplicates(self):
        ids = [v["videoId"] for v in analytics.published()]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 30)


if __name__ == "__main__":
    unittest.main()
