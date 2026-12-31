import copy
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import generate_narration  # noqa: E402
import preflight  # noqa: E402
import shotlist  # noqa: E402
from automation import analytics  # noqa: E402

TIMES = {"total": 500.0, "sentences": [
    {"text": f"Sentence number {n} is here.", "start": n * 5.0, "end": n * 5.0 + 4.5} for n in range(100)]}


def spec(n=100, **extra):
    shots = [{"cue": f"Sentence number {i} is", "color": "#000000"} for i in range(0, 100, 100 // n)]
    return {"channel": "forgotten-and-found", "timings": "", "narration": "", "shots": shots, **extra}


CARD = json.loads((Path(__file__).resolve().parents[1] / "docs" / "idea-card.example.json").read_text())
TODAY = date(2026, 12, 31)


class Idea(unittest.TestCase):
    def card(self, **changes):
        card = copy.deepcopy(CARD)
        for key, value in changes.items():
            *path, last = key.split("__")
            at = card
            for p in path:
                at = at[p]
            at[last] = value
        return card

    def bad(self, **changes):
        return " | ".join(preflight.check_idea(self.card(**changes), TODAY)[0])

    def test_example_card_passes(self):
        self.assertEqual(preflight.check_idea(CARD, TODAY)[0], [])

    def test_source_needs_a_tag_and_proof(self):
        self.assertIn("source tag", self.bad(source__tag=None))
        self.assertIn("no proof", self.bad(source__proof=[]))
        self.assertIn("needs a link", self.bad(source__proof="a video I saw"))
        self.assertIn("outside video's views", self.bad(source__numbers__outside_views=None))
        self.assertIn("usual views", self.bad(source__numbers__channel_usual_views=None))
        self.assertIn("under 2x", self.bad(source__numbers__outside_views=2000))
        self.assertIn("date", self.bad(source__numbers__date=""))

    def test_history_length_is_8_to_14_minutes(self):
        lim = preflight.shotlist.LIMITS["forgotten-and-found"]
        self.assertEqual((lim["min_len"], lim["max_len"]), (8 * 60, 14 * 60))

    def test_bedtime_thumbnail_is_the_story_name(self):
        def check(text):
            return preflight.check_idea(self.card(channel="sleepy-meadow-stories", title="Mimi the Little Lost Mitten | Bedtime Story",
                                                  thumbnail__words=text), TODAY)
        self.assertEqual(check("Mimi the Little Lost Mitten"), ([], []))
        self.assertIn("5 at most", str(check("Mimi the Very Little Lost Mitten")[0]))
        self.assertIn("story's name", str(check("Come back?")[1]))

    def test_tiny_proof_is_a_warning_not_a_fail(self):
        bad, warn = preflight.check_idea(self.card(source__numbers__outside_views=1323, source__numbers__channel_usual_views=13), TODAY)
        self.assertEqual(bad, [])
        self.assertIn("weak proof", warn[0])
        self.assertNotIn("weak proof", str(preflight.check_idea(self.card(), TODAY)))

    def test_old_proof_is_a_warning_not_a_fail(self):
        bad, warn = preflight.check_idea(self.card(source__numbers__date="2026-10-01"), TODAY)
        self.assertEqual(bad, [])
        self.assertIn("days old", warn[0])

    def test_proven_needs_our_video_id(self):
        ours = {"source__tag": "PROVEN", "source__numbers": {"our_views": 28}}
        self.assertIn("video id", self.bad(source__proof="the balloon one", **ours))
        self.assertIn("video id", self.bad(source__proof="Undertaking", **ours))
        self.assertEqual(self.bad(source__proof="TZ7f0baiW5M", **ours), "")
        self.assertEqual(self.bad(source__proof="youtube.com/shorts/dvS46MJik5A", **ours), "")
        self.assertEqual(self.bad(source__proof="https://youtu.be/dvS46MJik5A", **ours), "")

    def test_job_who_why_next(self):
        self.assertIn("job", self.bad(job="VIEWS"))
        for key in ("who", "why_stop", "what_next", "already_made_check"):
            self.assertIn(key, self.bad(**{key: " "}))
        self.assertIn("stop must be", self.bad(stop="maybe"))

    def test_title_thumbnail_and_opening(self):
        self.assertIn("100 or fewer", self.bad(title="x" * 101))
        bad, warn = preflight.check_idea(self.card(title="Nobody came back. " + "y" * 72), TODAY)
        self.assertEqual(bad, [])
        self.assertIn("hook must be in", warn[0])
        self.assertEqual(self.bad(format="short", title="x" * 71), "")
        self.assertIn("topic name plus colon", self.bad(title="Ravenser Odd: The Town the Sea Took"))
        self.assertIn("The Bunny Who", self.bad(channel="sleepy-meadow-stories", title="The Bunny Who Waited"))
        self.assertIn("missing thumbnail words", self.bad(thumbnail__words=""))
        self.assertIn("4 at most", self.bad(thumbnail__words="one two three four five"))
        self.assertIn("only repeat", self.bad(thumbnail__words="THEIR SHIP SANK"))
        self.assertIn("is empty", self.bad(first_30_seconds=""))
        self.assertIn("100 at most", self.bad(first_30_seconds="word " * 101))


class Silence(unittest.TestCase):
    def test_last_second_does_not_count(self):
        log = "silence_start: 3\nsilence_end: 4.2\nsilence_start: 9.1\nsilence_end: 10\n"
        self.assertEqual(preflight.silent_stretches(log, 10.0), [(3.0, 4.2)])
        self.assertEqual(preflight.silent_stretches("silence_start: 8.5\n", 10.0), [])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs ffmpeg")
    def test_video_with_a_silent_gap_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, sound, silent in (("gap", "volume=0:enable='between(t,2,3.5)'", True), ("bed", "anull", False)):
                out = Path(tmp) / f"{name}.mp4"
                subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=gray:s=1920x1080:r=5:d=6",
                                "-f", "lavfi", "-i", "sine=frequency=300:duration=6", "-af", sound, "-shortest",
                                "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", str(out)], check=True)
                with redirect_stdout(StringIO()):
                    bad = preflight.check_video(out)
                self.assertEqual(any("silence from" in b for b in bad), silent, bad)

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "needs numpy")
    def test_music_dips_but_stays_audible(self):
        import make_score
        gain = make_score.dip_gain(make_score.SR * 6, [[2.0, 4.0]])
        self.assertAlmostEqual(float(gain[make_score.SR * 3]), make_score.DIP, places=3)
        self.assertGreater(float(gain.min()), 0.3)
        self.assertEqual(float(gain[0]), 1.0)
        spec = {"total": 8.0, "seed": 1, "sections": [{"start": 0, "mood": "fog"}], "silences": [[3.0, 5.0]]}
        dip = make_score.build(spec)[int(3.2 * make_score.SR):int(4.8 * make_score.SR)]
        self.assertGreater(float(abs(dip).max()), 10 ** (-40 / 20))


class Shots(unittest.TestCase):
    def test_good_list_passes_and_covers_everything(self):
        s, total = shotlist.resolve(spec(), TIMES)
        self.assertEqual((s[0]["start"], s[-1]["end"], total), (0.0, 500.0, 500.0))
        for a, b in zip(s, s[1:]):
            self.assertEqual(a["end"], b["start"])

    def test_first_30_seconds(self):
        self.assertTrue(any("in the first 30 s" in b for b in shotlist.check(spec(), TIMES)))   # 6, needs 8

    def test_slow_pictures_flagged_for_history_not_bedtime(self):
        slow = spec(33)      # a picture every 15 s
        self.assertTrue(any("after the first 30 s, needs 10" in b for b in shotlist.check(slow, TIMES)))
        self.assertFalse(any("on average" in b for b in shotlist.check(spec(50), TIMES)))   # every 10 s is fine
        self.assertEqual(shotlist.check({**slow, "channel": "sleepy-meadow-stories"}, TIMES), [])

    def test_quick_start_does_not_excuse_a_slow_rest(self):
        fast = [{"text": f"Quick {n} one.", "start": n * 3.0, "end": n * 3.0 + 2.5} for n in range(10)]
        rest = [{"text": f"Slow {n} one.", "start": 30 + n * 12.0, "end": 41 + n * 12.0} for n in range(40)]
        times = {"total": 510.0, "sentences": fast + rest}
        shots = [{"cue": s["text"][:-5], "color": "#000000"} for s in fast + rest]
        self.assertTrue(any("every 12.0 s" in b for b in shotlist.check({**spec(), "shots": shots}, times)))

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


class Voices(unittest.TestCase):
    def test_every_voice_has_a_model_name(self):
        self.assertEqual(generate_narration.VOICES["joe"], "en_US-joe-medium.onnx")
        self.assertEqual(set(generate_narration.VOICES), {"lessac", "amy", "norman", "joe", "john", "kristin"})


class Net(unittest.TestCase):
    def test_a_blocked_tunnel_is_blocked_but_a_403_page_is_not(self):
        def tunnel(req, timeout):
            raise urllib.error.URLError("Tunnel connection failed: 403 Forbidden")

        def page(req, timeout):
            raise urllib.error.HTTPError(req.full_url, 403, "Forbidden", {}, None)
        with redirect_stdout(StringIO()) as out:
            self.assertEqual(len(preflight.check_net(tunnel)), len(preflight.SITES))
            self.assertEqual(preflight.check_net(page), [])
        self.assertIn("blocked Wikimedia photos: Tunnel connection failed", out.getvalue())


class WatchTime(unittest.TestCase):
    VIDEO = {"title": "t", "channel": "c", "videoId": "a", "privacy": "public"}

    def test_reads_rows_by_column_name(self):
        body = {"columnHeaders": [{"name": n} for n in ("video", "estimatedMinutesWatched", "averageViewDuration",
                                                        "averageViewPercentage")], "rows": [["a", 12, 53, 9.5]]}
        got = analytics.watch_time(["a"], "tok", lambda req: (200, {}, json.dumps(body).encode()))
        row = analytics.build([self.VIDEO], {}, None, got)["perVideo"][0]
        self.assertEqual((row["minutesWatched"], row["avgViewSeconds"], row["avgViewPercent"]), (12, 53, 9.5))

    def test_no_permission_means_null_not_a_crash(self):
        def refuse(req):
            raise analytics.youtube.YouTubeError("insufficientPermissions", "scope", 403)
        with redirect_stdout(StringIO()):
            got = analytics.watch_time(["a"], "tok", refuse)
        self.assertIsNone(analytics.build([self.VIDEO], {}, None, got)["perVideo"][0]["minutesWatched"])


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
