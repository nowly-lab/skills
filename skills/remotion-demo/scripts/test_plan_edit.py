import unittest

from plan_edit import output_size, plan, plan_segments, plan_zooms, to_crop

T0 = 1_000_000


def cmd(at, label=None, text_input=False):
    body = {"label": label} if label else {"x": 1}
    key = "inputTextCommand" if text_input else "tapOnElement"
    return {"command": {key: body}, "metadata": {"timestamp": at}}


class PlanSegments(unittest.TestCase):
    def test_no_actions_keeps_everything(self):
        self.assertEqual(plan_segments([], 12.0), [{"startSec": 0.0, "endSec": 12.0, "rate": 1}])

    def test_trims_head_and_tail(self):
        segs = plan_segments([5.0, 7.0], 20.0)
        self.assertEqual(segs, [{"startSec": 4.0, "endSec": 9.0, "rate": 1}])

    def test_speeds_up_a_long_wait(self):
        segs = plan_segments([5.0, 15.0], 30.0)
        self.assertEqual(segs, [
            {"startSec": 4.0, "endSec": 6.0, "rate": 1},
            {"startSec": 6.0, "endSec": 14.0, "rate": 4.0},
            {"startSec": 14.0, "endSec": 17.0, "rate": 1},
        ])


class PlanZooms(unittest.TestCase):
    def test_close_clicks_share_one_zoom(self):
        clicks = [{"atSec": 6.0, "x": 0.2, "y": 0.3}, {"atSec": 7.5, "x": 0.25, "y": 0.35}]
        zooms = plan_zooms(clicks, first_kept=0.0)
        self.assertEqual(len(zooms), 1)
        self.assertEqual((zooms[0]["startSec"], zooms[0]["endSec"]), (5.0, 9.0))
        self.assertAlmostEqual(zooms[0]["cx"], 0.225, places=3)

    def test_far_clicks_get_their_own_zoom_without_overlap(self):
        clicks = [{"atSec": 6.0, "x": 0.1, "y": 0.1}, {"atSec": 9.5, "x": 0.9, "y": 0.9}]
        zooms = plan_zooms(clicks, first_kept=0.0)
        self.assertEqual(len(zooms), 2)
        self.assertGreaterEqual(zooms[1]["startSec"], zooms[0]["endSec"])

    def test_first_seconds_of_output_stay_wide(self):
        self.assertEqual(plan_zooms([{"atSec": 3.7, "x": 0.5, "y": 0.5}], first_kept=3.5), [])
        zooms = plan_zooms([{"atSec": 4.5, "x": 0.5, "y": 0.5}], first_kept=3.5)
        self.assertEqual(zooms[0]["startSec"], 4.0)

    def test_no_clicks_no_zoom(self):
        self.assertEqual(plan_zooms([], 0.0), [])


class Crop(unittest.TestCase):
    def test_clicks_move_into_the_cropped_frame(self):
        out = to_crop([{"atSec": 1, "x": 0.5, "y": 0.553}], {"x": 0, "y": 0.106, "width": 1, "height": 0.894})
        self.assertEqual(out[0]["x"], 0.5)
        self.assertAlmostEqual(out[0]["y"], 0.5, places=3)

    def test_output_size_is_even_and_keeps_the_aspect(self):
        w, h = output_size(1200, 1364, {"x": 0, "y": 0.106, "width": 1, "height": 0.894}, 720)
        self.assertEqual((w % 2, h % 2), (0, 0))
        self.assertEqual(max(w, h), 720)
        self.assertAlmostEqual(w / h, 1200 / (1364 * 0.894), places=2)


class Plan(unittest.TestCase):
    def test_ios_take_uses_taps_and_labels(self):
        take = {"recordingStartedAt": T0,
                "taps": [{"at": T0 + 6000, "x": 0.5, "y": 0.8}],
                "commands": [cmd(T0 + 5800, "Start a session"), cmd(T0 + 9000, "Done")]}
        p = plan(take, "/x/take.mp4", 1206, 2622, 14.0)
        self.assertEqual(p["video"], "take.mp4")
        self.assertEqual(p["clicks"], [{"atSec": 6.0, "x": 0.5, "y": 0.8}])
        self.assertEqual([c["text"] for c in p["callouts"]], ["Start a session", "Done"])
        self.assertEqual(p["callouts"][0]["endSec"], 9.0)
        self.assertLessEqual(p["callouts"][-1]["endSec"], p["segments"][-1]["endSec"])
        self.assertEqual(p["callouts"][0]["y"], 88)

    def test_callouts_move_up_once_typing_starts(self):
        take = {"recordingStartedAt": T0, "taps": [],
                "commands": [cmd(T0 + 3000, "Type"), cmd(T0 + 3500, text_input=True), cmd(T0 + 5000, "Sent")]}
        p = plan(take, "take.mp4", 400, 800, 10.0)
        self.assertEqual([c["y"] for c in p["callouts"]], [88, 12])

    def test_web_take_uses_pointer_events_and_crop(self):
        take = {"taps": [{"at": T0 + 1, "x": 0.9, "y": 0.9}], "commands": []}
        pointer = [{"at": T0 + 5600, "x": 0.5, "y": 0.553}, {"at": T0 + 6000, "x": 0.5, "y": 0.553, "click": True}]
        crop = {"x": 0, "y": 0.106, "width": 1, "height": 0.894}
        p = plan(take, "take.mp4", 1200, 1364, 20.0, started=T0, pointer=pointer, crop=crop)
        self.assertEqual(len(p["clicks"]), 1)
        self.assertAlmostEqual(p["clicks"][0]["y"], 0.5, places=3)
        self.assertEqual(p["crop"], crop)

    def test_missing_start_is_an_error(self):
        with self.assertRaises(ValueError):
            plan({"taps": [], "commands": []}, "take.mp4", 100, 100, 5.0)

    def test_events_outside_the_video_are_dropped(self):
        take = {"recordingStartedAt": T0, "taps": [{"at": T0 - 500, "x": 0.1, "y": 0.1}],
                "commands": [cmd(T0 + 60000, "Too late")]}
        p = plan(take, "take.mp4", 100, 100, 5.0)
        self.assertEqual(p["clicks"], [])
        self.assertEqual(p["callouts"], [])
        self.assertEqual(p["segments"], [{"startSec": 0.0, "endSec": 5.0, "rate": 1}])


if __name__ == "__main__":
    unittest.main()
