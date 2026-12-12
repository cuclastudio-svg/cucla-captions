import unittest
from captions import convert


class TestExport(unittest.TestCase):
    def setUp(self):
        self.row = dict(start=0, end=1, text="Tiếng Việt")

    def test_srt(self):
        self.assertEqual(convert({"cues":[self.row]}),
                         "1\n00:00:00,000 --> 00:00:01,000\nTiếng Việt\n")

    def test_vtt(self):
        self.assertTrue(convert([self.row], "vtt", 3600123).startswith(
            "WEBVTT\n\n1\n01:00:00.123 --> 01:00:01.123"))

    def test_rollover(self):
        self.assertIn("00:01:00,000", convert([dict(self.row, end=59.9999)]))

    def test_overlap(self):
        with self.assertRaisesRegex(ValueError, "cue 2"):
            convert([self.row, self.row])

    def test_invalid(self):
        for value in [None, [], [{}], [False], [dict(self.row, text=" ")],
                      [dict(self.row, end=float("nan"))], [dict(self.row, end=0.0001)]]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                convert(value)

    def test_shift(self):
        with self.assertRaises(ValueError):
            convert([self.row], offset=-1)

    def test_literal(self):
        self.assertIn("A &amp; B\n&lt;c&gt;", convert([dict(self.row, text="A & B\n\n<c>")], "vtt"))
