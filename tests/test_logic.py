# Logic tests that run on a regular PC (no board needed).
# Run from the repo folder:  python -m unittest discover tests

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "firmware"))

import config                      # noqa: E402
from sun import sun_position       # noqa: E402
from aiming import aim_at_sun, backtrack, keep_in_limits, flat_angle  # noqa: E402
from sensing import update_tracking  # noqa: E402
import state as state_module       # noqa: E402


class TestSun(unittest.TestCase):
    def test_summer_solstice_noon(self):
        # 40 N, 0 E, around solar noon: sun ~73.4 degrees up, due south
        el, az = sun_position(2026, 6, 21, 12, 2, 0, 40.0, 0.0)
        self.assertAlmostEqual(el, 90 - 40 + 23.44, delta=0.5)
        self.assertAlmostEqual(az, 180, delta=3)

    def test_winter_solstice_noon(self):
        el, az = sun_position(2026, 12, 21, 11, 58, 0, 40.0, 0.0)
        self.assertAlmostEqual(el, 90 - 40 - 23.44, delta=0.5)
        self.assertAlmostEqual(az, 180, delta=3)

    def test_morning_sun_is_east(self):
        el, az = sun_position(2026, 3, 20, 8, 0, 0, 40.0, 0.0)
        self.assertGreater(el, 0)
        self.assertTrue(90 < az < 140)

    def test_midnight_sun_is_down(self):
        el, _ = sun_position(2026, 3, 20, 0, 0, 0, 40.0, 0.0)
        self.assertLess(el, 0)


class TestAiming(unittest.TestCase):
    def setUp(self):
        self.saved = {k: getattr(config, k) for k in dir(config) if k.isupper()}
        config.ROOF_PITCH_DEG = 0.0
        config.ROOF_FACING_DEG = 180.0
        config.PANEL_WIDTH_M = 0.0
        config.ROW_SPACING_M = 0.0

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(config, k, v)

    def test_sun_overhead_lies_flat(self):
        rel_az, zenith = aim_at_sun(90, 180)
        self.assertAlmostEqual(zenith, 0, places=3)
        self.assertEqual(keep_in_limits((rel_az, zenith)), flat_angle())

    def test_flat_roof_matches_sky_angles(self):
        rel_az, zenith = aim_at_sun(30, 135)   # southeast, 30 up
        self.assertAlmostEqual(rel_az, -45, places=3)
        self.assertAlmostEqual(zenith, 60, places=3)

    def test_roof_pitch_reduces_tilt(self):
        # Sun due south 50 up on a 30-degree south roof: only 10 degrees off the roof's normal
        config.ROOF_PITCH_DEG = 30.0
        _, zenith = aim_at_sun(50, 180)
        self.assertAlmostEqual(zenith, 10, places=3)

    def test_sun_behind_roof(self):
        config.ROOF_PITCH_DEG = 30.0
        self.assertIsNone(aim_at_sun(10, 0))   # low sun to the north

    def test_flip_when_sun_behind_pan_range(self):
        pan, tilt = keep_in_limits((120, 40))
        self.assertEqual(pan, config.PAN_CENTER + config.PAN_DIRECTION * -60)
        self.assertEqual(tilt, config.TILT_FLAT - config.TILT_DIRECTION * 40)

    def test_limits_are_respected(self):
        pan, tilt = keep_in_limits((0, 89))
        self.assertTrue(config.TILT_MIN <= tilt <= config.TILT_MAX)
        self.assertTrue(config.PAN_MIN <= pan <= config.PAN_MAX)


class TestBacktrack(unittest.TestCase):
    def setUp(self):
        self.saved = (config.PANEL_WIDTH_M, config.ROW_SPACING_M)
        config.PANEL_WIDTH_M, config.ROW_SPACING_M = 1.0, 2.0   # coverage 0.5

    def tearDown(self):
        config.PANEL_WIDTH_M, config.ROW_SPACING_M = self.saved

    def test_high_sun_unchanged(self):
        self.assertEqual(backtrack((0, 30)), (0, 30))

    def test_low_sun_tilts_back(self):
        _, zenith = backtrack((0, 80))
        self.assertAlmostEqual(zenith, 10.3, delta=0.2)

    def test_off_when_not_configured(self):
        config.PANEL_WIDTH_M = 0
        self.assertEqual(backtrack((0, 80)), (0, 80))


class TestCloudLockout(unittest.TestCase):
    def test_hysteresis(self):
        stop, start = config.STOP_LEVEL_W, config.START_LEVEL_W
        mid = (stop + start) / 2
        self.assertFalse(update_tracking(stop - 0.01, True))   # gets dark: stop
        self.assertFalse(update_tracking(mid, False))          # in between: stay stopped
        self.assertTrue(update_tracking(start + 0.01, False))  # bright again: resume
        self.assertTrue(update_tracking(mid, True))            # in between: keep going


class TestState(unittest.TestCase):
    def test_round_trip(self):
        s = {"pan": 120, "tilt": 40, "tracking": False, "last_sync": 1795000000}
        state_module.save_state(s)
        self.assertEqual(state_module.load_state(), s)


if __name__ == "__main__":
    unittest.main()
