import unittest

from visionmotion.motion import MotionDirectionTracker


class MotionDirectionTrackerTests(unittest.TestCase):
    def test_detects_right_motion(self):
        tracker = MotionDirectionTracker(history_size=3, movement_threshold=0.01)
        tracker.update(0.10, 0.10)
        tracker.update(0.14, 0.10)
        self.assertEqual(tracker.update(0.18, 0.10), "right")

    def test_detects_up_motion(self):
        tracker = MotionDirectionTracker(history_size=3, movement_threshold=0.01)
        tracker.update(0.30, 0.30)
        tracker.update(0.30, 0.26)
        self.assertEqual(tracker.update(0.30, 0.20), "up")

    def test_ignores_small_movement(self):
        tracker = MotionDirectionTracker(history_size=3, movement_threshold=0.05)
        tracker.update(0.30, 0.30)
        tracker.update(0.32, 0.32)
        self.assertIsNone(tracker.update(0.33, 0.33))


if __name__ == "__main__":
    unittest.main()
