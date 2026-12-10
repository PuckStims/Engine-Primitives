"""Standalone synthetic tests for positive-residual peak decisions."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reference import analyze_peaks


class PeakReferenceTests(unittest.TestCase):
    def test_prominence_and_separation_trace(self):
        result = analyze_peaks([0, 3, 1, 2, 0], min_prominence=.5, min_separation=3)
        self.assertEqual(tuple(row.index for row in result.accepted), (1,))
        self.assertEqual(tuple(row.index for row in result.considered), (1, 3))
        self.assertEqual(result.considered[0].prominence, 3)
        self.assertEqual(result.considered[1].prominence, 1)
        self.assertEqual(result.considered[1].reason, "within_min_separation_of:1")
        self.assertEqual(tuple(row.index for row in analyze_peaks([0, 3, 1, 2, 0], min_separation=2).accepted), (1, 3))

    def test_threshold_plateau_and_deterministic_tie(self):
        result = analyze_peaks([0, 2, 2, 0])
        self.assertEqual(tuple(row.index for row in result.accepted), (1,))
        self.assertEqual((result.accepted[0].plateau_start, result.accepted[0].plateau_end), (1, 2))
        tied = analyze_peaks([0, 1, 0, 1, 0], min_separation=3)
        self.assertEqual(tuple(row.index for row in tied.accepted), (1,))
        self.assertEqual(tied.considered[1].reason, "within_min_separation_of:1")
        rejected = analyze_peaks([0, 1, 0], min_prominence=2)
        self.assertEqual(rejected.accepted, ())
        self.assertEqual(rejected.considered[0].reason, "below_min_prominence")

    def test_missing_boundary_negative_and_invalid(self):
        self.assertEqual(tuple(row.index for row in analyze_peaks([0, 1, None, 0, 2, 0]).accepted), (4,))
        self.assertEqual(analyze_peaks([1, 0, 1]).considered, ())
        self.assertEqual(analyze_peaks([-1, -.1, -1]).considered, ())
        for values in ([0, float("nan"), 0], [0, float("inf"), 0], [0, True, 0]):
            with self.assertRaises(ValueError):
                analyze_peaks(values)
        with self.assertRaises(ValueError):
            analyze_peaks([0, 1, 0], min_separation=0)
        with self.assertRaises(ValueError):
            analyze_peaks([0, 1, 0], min_prominence=float("nan"))


if __name__ == "__main__":
    unittest.main()
