import argparse
import json
import struct
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from automation import publish, rules, youtube
from pipeline.preflight import card_errors

ROOT = Path(__file__).resolve().parent.parent
POST = ROOT / "channels/sleepy-meadow-stories/posts/15-sleepy-meadow-payload.json"
SHORT = ROOT / "channels/forgotten-and-found/shorts/02-dutchman-teaser-payload.json"


def jpeg(w=1280, h=720, extra=0):
    app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\0" + b"\0" * 9
    sof = b"\xff\xc0" + struct.pack(">HBHHB", 17, 8, h, w, 3) + b"\0" * 9
    return b"\xff\xd8" + app0 + sof + b"\0" * extra + b"\xff\xd9"


def png(w=1280, h=720):
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", w, h) + b"\0" * 9


class Thumbnail(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.dir = Path(d.name)
        self.video = self.file("v.mp4", b"video")

    def file(self, name, data):
        f = self.dir / name
        f.write_bytes(data)
        return str(f)

    def args(self, post=POST, thumb=None, h=None):
        return argparse.Namespace(post=str(post), video=self.video, thumb=thumb, hash=h)

    def card(self, post, name="99-x-idea.json", short=False, **changes):
        """An idea card that passes, for the payload at `post`."""
        p = rules.load_post(post)
        folder = post.parent if short else post.parent.parent / "scripts"
        folder.mkdir(parents=True, exist_ok=True)
        base = json.loads((ROOT / "docs/idea-card.example.json").read_text())
        base.update(channel=p["channel"], format="short" if short else "long", title=p["title"])
        base["source"] = {"tag": "KATIE", "proof": ["test idea"]}
        base.update(changes)
        f = folder / name
        f.write_text(json.dumps(base))
        return f

    def test_no_video_without_a_passing_idea_card(self):
        for src, kind, short in ((POST, "posts", False), (SHORT, "shorts", True)):
            post = self.dir / rules.channel_of(src) / kind / "99-x-payload.json"
            post.parent.mkdir(parents=True)
            raw = json.loads(src.read_text())
            raw["posts"][0]["settings"]["title"] = "Nobody Came Back for Her"
            post.write_text(json.dumps(raw))
            p, t = rules.load_post(post), self.file("a.jpg", jpeg())
            def errs():
                return " ".join(card_errors(post, p))
            self.assertIn("no idea card", errs())
            with mock.patch("sys.stderr"), mock.patch.object(youtube, "access_token") as tok:
                self.assertEqual(publish.cmd_check(self.args(post, t)), 2)
                h = rules.approval_hash(p, self.video, t)
                self.assertEqual(publish.cmd_publish(self.args(post, t, h)), 2)   # approved, still refused
                tok.assert_not_called()
            f = self.card(post, short=short)
            self.assertEqual(errs(), "")
            with mock.patch("builtins.print"):
                self.assertEqual(publish.cmd_check(self.args(post, t)), 0)
            for change, says in (({"stop": "maybe"}, "stop must be"), ({"source": {}}, "no source tag"),
                                 ({"title": "Another story"}, "title isn't"), ({"format": "x"}, "format"),
                                 ({"channel": "other"}, "another channel")):
                self.card(post, short=short, **change)
                self.assertIn(says, errs())
            f.write_text("not json")
            self.assertIn("can't be read", errs())
            self.card(post, short=short)
            self.card(post, name="99-y-idea.json", short=short)
            self.assertIn("more than one", errs())

    def test_sizes_read(self):
        self.assertEqual(rules.picture_size(jpeg()), (1280, 720, "JPEG"))
        self.assertEqual(rules.picture_size(png(640, 360)), (640, 360, "PNG"))
        self.assertIsNone(rules.picture_size(b"not a picture"))

    def test_bad_files_refused(self):
        self.assertEqual(rules.thumbnail_errors(self.file("ok.jpg", jpeg())), [])
        self.assertTrue(rules.thumbnail_errors(self.file("small.jpg", jpeg(1024, 576))))
        self.assertTrue(rules.thumbnail_errors(self.file("big.jpg", jpeg(extra=2 * 1024 * 1024))))
        self.assertTrue(rules.thumbnail_errors(self.file("txt.jpg", b"hello there")))

    def test_long_video_without_thumbnail_refused_with_instructions(self):
        for thumb in (None, str(self.dir / "missing.jpg")):
            errs = rules.validate_thumbnail(rules.load_post(POST), thumb)
            self.assertIn("staged/<tag>/thumbnail.jpg", errs[0])
        with mock.patch("sys.stderr"):
            self.assertEqual(publish.cmd_check(self.args()), 2)

    def test_short_may_skip_it(self):
        p = rules.load_post(SHORT)
        self.assertTrue(p["short"])
        self.assertEqual(rules.validate_thumbnail(p, None), [])

    def test_hash_covers_thumbnail(self):
        p = rules.load_post(POST)
        a, b = self.file("a.jpg", jpeg()), self.file("b.jpg", jpeg(extra=1))
        hashes = {rules.approval_hash(p, self.video, t) for t in (None, a, b)}
        self.assertEqual(len(hashes), 3)

    def test_summary_ends_with_hash(self):
        p, t = rules.load_post(POST), self.file("a.jpg", jpeg())
        text = publish.summary(p, self.video, "HASH", t)
        self.assertEqual(text.splitlines()[-1], "HASH")   # publish.yml reads the last line
        self.assertIn("1280x720", text)

    def test_title_limit_is_100_for_every_video(self):
        p = {**rules.load_post(SHORT), "short": False, "title": "x" * 101}
        self.assertTrue(any("over 100" in e for e in rules.validate(p)))
        self.assertFalse(any("over 100" in e for e in rules.validate({**p, "title": "x" * 100})))

    def test_request_shape(self):
        t = self.file("a.jpg", jpeg())
        with mock.patch.object(youtube, "_call", return_value=(200, {}, b'{"items":[{}]}')) as call:
            youtube.set_thumbnail("abc", t, "tok")
        req = call.call_args[0][0]
        self.assertIn("/upload/youtube/v3/thumbnails/set?videoId=abc&uploadType=media", req.full_url)
        self.assertEqual((req.get_method(), req.get_header("Content-type"), req.data), ("POST", "image/jpeg", jpeg()))

    def publish(self, side_effect):
        """Run cmd_publish with YouTube faked; returns (exit code, recorded result, upload calls)."""
        post = self.dir / "channels/sleepy-meadow-stories/posts/99-x-payload.json"
        post.parent.mkdir(parents=True)
        raw = json.loads(POST.read_text())
        raw["posts"][0]["settings"]["title"] = "Nobody Came Back for Him"
        post.write_text(json.dumps(raw))
        self.card(post)
        t = self.file("a.jpg", jpeg())
        h = rules.approval_hash(rules.load_post(post), self.video, t)
        with mock.patch.object(youtube, "access_token", return_value="tok"), \
             mock.patch.object(youtube, "upload", return_value="vid") as up, \
             mock.patch.object(youtube, "verify", return_value={"privacyStatus": "public"}), \
             mock.patch.object(youtube, "set_thumbnail", side_effect=side_effect), \
             mock.patch.object(publish.time, "sleep"), mock.patch("builtins.print"), \
             mock.patch.dict("os.environ", {"GITHUB_OUTPUT": str(self.dir / "out")}):
            code = publish.cmd_publish(self.args(post, t, h))
        rec = json.loads((post.parent / "99-x-payload.result.json").read_text())
        return code, rec, up.call_count, (self.dir / "out").read_text()

    def test_thumbnail_set_after_upload(self):
        code, rec, ups, out = self.publish([None])
        self.assertEqual((code, rec["thumbnail"], ups), (0, "set", 1))
        self.assertIn("thumbnail=set", out)

    def test_refused_thumbnail_is_reported_but_never_reuploads(self):
        code, rec, ups, out = self.publish(youtube.YouTubeError("forbidden", "no", 403))
        self.assertEqual((code, rec["videoId"], rec["thumbnail"], ups), (0, "vid", "failed: forbidden", 1))
        self.assertIn("thumbnail=failed: forbidden", out)

    def test_retries_a_slow_video(self):
        _, rec, _, _ = self.publish([youtube.YouTubeError("videoNotFound", "", 404), None])
        self.assertEqual(rec["thumbnail"], "set")


if __name__ == "__main__":
    unittest.main()
