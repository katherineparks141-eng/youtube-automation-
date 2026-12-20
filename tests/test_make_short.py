import unittest

from pipeline.make_short import caption_chunks, chunk_windows, shot_frames


class MakeShort(unittest.TestCase):
    def test_chunks_are_short_and_keep_all_words(self):
        text = "Can't believe people are still gatekeeping this. The real report."
        chunks = caption_chunks(text)
        self.assertTrue(all(len(c.split()) <= 3 for c in chunks))
        self.assertEqual(" ".join(chunks), text)

    def test_windows_fill_the_span_in_order(self):
        w = chunk_windows(["ab", "cdef"], 1.0, 4.0)
        self.assertAlmostEqual(w[0][2], 2.0)
        self.assertAlmostEqual(w[-1][2], 4.0)

    def test_shots_cover_whole_video_without_gaps(self):
        shots = [{"lines": [0]}, {"lines": [1, 2]}]
        times = [(0, 2), (2.3, 4), (4.3, 6)]
        w = shot_frames(shots, times, 6.5)
        self.assertEqual(w[0][0], 0.0)
        self.assertAlmostEqual(w[0][1], w[1][0])
        self.assertEqual(w[-1][1], 6.5)


if __name__ == "__main__":
    unittest.main()
