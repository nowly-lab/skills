import unittest

from beat_frames import beats, output_frame

PROPS = {"fps": 30, "segments": [{"startSec": 4.0, "endSec": 6.0, "rate": 1},
                                 {"startSec": 6.0, "endSec": 14.0, "rate": 4.0},
                                 {"startSec": 14.0, "endSec": 16.5, "rate": 1}],
         "callouts": [{"startSec": 5.0, "endSec": 15.0, "text": "a", "y": 88}],
         "zooms": [{"startSec": 14.0, "endSec": 16.0, "cx": 0.5, "cy": 0.5, "scale": 1.6}]}


class OutputFrame(unittest.TestCase):
    def test_maps_through_trim_and_speed(self):
        self.assertEqual(output_frame(PROPS, 4.0), 0)
        self.assertEqual(output_frame(PROPS, 5.0), 30)
        self.assertEqual(output_frame(PROPS, 10.0), 60 + 30)   # 4 s into a 4x span = 1 s of output
        self.assertEqual(output_frame(PROPS, 15.0), 60 + 60 + 30)

    def test_float_noise_does_not_land_a_frame_early(self):
        self.assertEqual(output_frame(PROPS, 4.3), 9)

    def test_clamps_outside_the_kept_video(self):
        self.assertEqual(output_frame(PROPS, 1.0), 0)
        self.assertEqual(output_frame(PROPS, 99.0), 60 + 60 + 75 - 1)

    def test_one_still_per_callout_and_zoom(self):
        self.assertEqual([n for _, n in beats(PROPS)], ["callout1", "zoom1"])


if __name__ == "__main__":
    unittest.main()
