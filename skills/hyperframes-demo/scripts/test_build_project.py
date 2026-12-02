import json
import os
import re
import tempfile
import unittest

from build_project import beats, build, check_errors, output_sec, timed

PROPS = {
    "video": "take.mp4", "fps": 30, "durationSec": 20.0,
    "crop": {"x": 0, "y": 0.1, "width": 1, "height": 0.9},
    "segments": [{"startSec": 4.0, "endSec": 7.0, "rate": 1},
                 {"startSec": 7.0, "endSec": 13.0, "rate": 4.0},
                 {"startSec": 13.0, "endSec": 17.0, "rate": 1}],
    "zooms": [{"startSec": 5.0, "endSec": 6.5, "cx": 0.2, "cy": 0.3, "scale": 1.6}],
    "clicks": [{"atSec": 6.0, "x": 0.2, "y": 0.3}, {"atSec": 15.0, "x": 0.7, "y": 0.5}],
    "callouts": [{"startSec": 5.0, "endSec": 15.0, "text": "Pick <one> & go", "y": 88}],
    "captions": [{"startSec": 14.0, "endSec": 16.0, "text": "hello"}],
    "blurs": [{"startSec": 4.0, "endSec": 6.0, "x": 0.5, "y": 0.0, "width": 0.4, "height": 0.1}],
    "output": {"width": 764, "height": 776, "pad": 28},
}


class OutputSec(unittest.TestCase):
    def test_maps_through_trim_and_speed(self):
        segs = PROPS["segments"]
        self.assertEqual(output_sec(segs, 4.0), 0)
        self.assertEqual(output_sec(segs, 10.0), 3.75)
        self.assertEqual(output_sec(segs, 15.0), 6.5)

    def test_clamps_outside_the_kept_video(self):
        segs = PROPS["segments"]
        self.assertEqual(output_sec(segs, 1.0), 0)
        self.assertEqual(output_sec(segs, 99.0), 8.5)


class Timed(unittest.TestCase):
    def test_everything_is_in_output_seconds(self):
        t = timed(PROPS)
        self.assertEqual(t["duration"], 8.5)
        self.assertEqual([(v["start"], v["duration"], v["mediaStart"], v["rate"]) for v in t["videos"]],
                         [(0, 3, 4.0, 1), (3, 1.5, 7.0, 4.0), (4.5, 4, 13.0, 1)])
        self.assertEqual((t["zooms"][0]["start"], t["zooms"][0]["end"]), (1.0, 2.5))
        self.assertEqual(t["clicks"][1]["at"], 6.5)
        self.assertEqual((t["callouts"][0]["start"], t["callouts"][0]["end"]), (1.0, 6.5))

    def test_one_snapshot_per_callout_and_zoom(self):
        self.assertEqual(beats(timed(PROPS)), [("1.75", "zoom1"), ("1.8", "callout1")])


class Edges(unittest.TestCase):
    def test_items_inside_a_cut_are_dropped(self):
        props = dict(PROPS, captions=[{"startSec": 1.0, "endSec": 2.0, "text": "cut"}],
                     blurs=[{"startSec": 18.0, "endSec": 19.0, "x": 0, "y": 0, "width": 1, "height": 1}])
        t = timed(props)
        self.assertEqual((t["captions"], t["blurs"]), ([], []))

    def test_clips_meet_exactly(self):
        props = dict(PROPS, segments=[{"startSec": 0.0, "endSec": 1.0, "rate": 3.0},
                                      {"startSec": 1.0, "endSec": 2.0, "rate": 3.0},
                                      {"startSec": 2.0, "endSec": 3.0, "rate": 1}])
        vs = timed(props)["videos"]
        for a, b in zip(vs, vs[1:]):
            self.assertEqual(round(a["start"] + a["duration"], 3), b["start"])

    def test_beat_seconds_match_snapshot_file_names(self):
        props = dict(PROPS, zooms=[], callouts=[{"startSec": 6.2, "endSec": 15.0, "text": "a", "y": 88}])
        self.assertEqual(beats(timed(props)), [("3", "callout1")])  # 6.2 -> 2.2 out, + 0.8 = 3, printed as at-3s

    def test_beats_at_the_same_second_both_get_a_still(self):
        props = dict(PROPS, zooms=[{"startSec": 5.0, "endSec": 6.6, "cx": 0.2, "cy": 0.3, "scale": 1.6}])
        got = beats(timed(props))
        self.assertEqual(sorted(n for _, n in got), ["callout1", "zoom1"])
        self.assertEqual(len({s for s, _ in got}), 2)

    def test_a_near_zero_segment_is_skipped(self):
        props = dict(PROPS, segments=[{"startSec": 4.0, "endSec": 4.0004, "rate": 1}] + PROPS["segments"])
        self.assertEqual(len(timed(props)["videos"]), 3)


class CheckErrors(unittest.TestCase):
    def test_lists_error_findings_only(self):
        report = {"lint": {"findings": [{"severity": "error", "code": "a", "message": "bad"},
                                        {"severity": "warning", "code": "b", "message": "meh"}]},
                  "layout": [{"findings": [{"severity": "error", "code": "c", "message": "worse"}]}]}
        self.assertEqual(check_errors(report), ["a: bad", "c: worse"])


class Build(unittest.TestCase):
    def test_writes_a_project_with_one_video_clip_per_segment(self):
        with tempfile.TemporaryDirectory() as d:
            build(PROPS, d)
            html = open(os.path.join(d, "index.html"), encoding="utf-8").read()
            videos = re.findall(r"<video [^>]*>", html)
            self.assertEqual(len(videos), 3)
            self.assertIn('data-media-start="7.0"', videos[1])
            self.assertIn('data-playback-rate="4.0"', videos[1])
            self.assertTrue(all("muted" in v and 'src="assets/take.mp4"' in v for v in videos))
            self.assertIn('data-duration="8.5"', html)
            self.assertIn("Pick &lt;one&gt; &amp; go", html)  # text is escaped
            self.assertIn("hf-seek", html)
            self.assertNotIn("https://", html)  # nothing is fetched at render time
            edit = json.loads(re.search(r"const EDIT = (\{.*?\});\n", html).group(1))
            self.assertEqual(edit["zooms"][0]["start"], 1.0)

    def test_any_take_becomes_assets_take_mp4(self):
        with tempfile.TemporaryDirectory() as d:
            build(dict(PROPS, video="clip.webm"), d)
            self.assertIn('src="assets/take.mp4"', open(os.path.join(d, "index.html"), encoding="utf-8").read())

    def test_numbers_from_props_are_cast(self):
        props = dict(PROPS, callouts=[{"startSec": 5.0, "endSec": 6.0, "text": "a", "y": '50" onload="x'}])
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                build(props, d)

    def test_text_cannot_close_the_script(self):
        props = dict(PROPS, callouts=[{"startSec": 5.0, "endSec": 6.0, "text": "</script><b>", "y": 88}])
        with tempfile.TemporaryDirectory() as d:
            build(props, d)
            html = open(os.path.join(d, "index.html"), encoding="utf-8").read()
            self.assertEqual(html.count("</script>"), 1)


if __name__ == "__main__":
    unittest.main()
