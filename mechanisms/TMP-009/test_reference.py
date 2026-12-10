"""Standalone mathematical tests for the cyclic scheduling reference."""

from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reference import CyclicSchedule, Phase


class CyclicScheduleTests(unittest.TestCase):
    def setUp(self):
        self.schedule = CyclicSchedule(0, 12, (Phase("a", Fraction(1, 4)), Phase("b", Fraction(3, 4))))

    def test_boundary_and_negative_cycle(self):
        self.assertEqual(self.schedule.phase_at(0).phase_name, "a")
        self.assertEqual(self.schedule.phase_at(3).phase_name, "b")
        self.assertEqual(self.schedule.phase_at(12).cycle_index, 1)
        self.assertEqual(self.schedule.phase_at(-1).cycle_index, -1)
        self.assertEqual(self.schedule.phase_at(-1).phase_name, "b")

    def test_periodicity_and_exact_partition(self):
        for point in (Fraction(-13, 2), 0, Fraction(5, 3), 12):
            before = self.schedule.phase_at(point)
            after = self.schedule.phase_at(point + 12)
            self.assertEqual(before.phase_name, after.phase_name)
            self.assertEqual(after.cycle_index, before.cycle_index + 1)
        parts = self.schedule.segments(-2, 26)
        self.assertEqual(parts[0].start, -2)
        self.assertEqual(parts[-1].end, 26)
        self.assertEqual(sum((part.end - part.start for part in parts), Fraction(0)), 28)
        self.assertTrue(all(a.end == b.start for a, b in zip(parts, parts[1:])))
        self.assertTrue(all(part.start < part.end for part in parts))

    def test_empty_query_and_invalid_policy(self):
        self.assertEqual(self.schedule.segments(2, 2), ())
        with self.assertRaises(ValueError):
            self.schedule.segments(3, 2)
        with self.assertRaises(ValueError):
            CyclicSchedule(0, 0, (Phase("a", 1),))
        with self.assertRaises(ValueError):
            CyclicSchedule(0, 10, (Phase("a", Fraction(1, 3)), Phase("b", Fraction(1, 3))))
        with self.assertRaises(ValueError):
            CyclicSchedule(0, 10, (Phase("a", Fraction(1, 2)), Phase("a", Fraction(1, 2))))
        with self.assertRaises(ValueError):
            CyclicSchedule(0.0, 10, (Phase("a", 1),))


if __name__ == "__main__":
    unittest.main()
