"""Standalone positive-residual peak selection with retained decisions.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved.
No open-source license has been granted.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Sequence


@dataclass(frozen=True)
class PeakDecision:
    index: int
    height: float
    prominence: float
    left_base: int
    right_base: int
    plateau_start: int
    plateau_end: int
    accepted: bool
    reason: str


@dataclass(frozen=True)
class PeakAnalysis:
    accepted: tuple[PeakDecision, ...]
    considered: tuple[PeakDecision, ...]


def _validated(values: Sequence[float | None]) -> tuple[float | None, ...]:
    if not isinstance(values, (tuple, list)):
        raise ValueError("values must be a sequence")
    result = []
    for value in values:
        if value is None:
            result.append(None)
        elif isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
            raise ValueError("values must be finite numbers or None")
        else:
            result.append(float(value))
    return tuple(result)


def _prominence(values: tuple[float | None, ...], peak_start: int, peak_end: int,
                run_start: int, run_end: int) -> tuple[float, int, int]:
    height = values[peak_start]
    left_min = height
    left_base = peak_start
    for index in range(peak_start - 1, run_start - 1, -1):
        if values[index] >= height:
            break
        if values[index] < left_min:
            left_min, left_base = values[index], index
    right_min = height
    right_base = peak_end
    for index in range(peak_end + 1, run_end + 1):
        if values[index] >= height:
            break
        if values[index] < right_min:
            right_min, right_base = values[index], index
    return height - max(left_min, right_min), left_base, right_base


def analyze_peaks(values: Sequence[float | None], *, min_prominence: float = 0.0,
                  min_separation: int = 1) -> PeakAnalysis:
    """Select positive local maxima; retain every considered maximum and reason.

    `None` splits the series into independent contiguous runs. Endpoints of a
    run are not candidates. Flat peak plateaus use the lower midpoint index.
    Greater/equal-height points stop each prominence scan. Accepted peaks are
    greedily spaced in descending prominence, height, then ascending index.
    """
    samples = _validated(values)
    if isinstance(min_prominence, bool) or not isinstance(min_prominence, (int, float)) or not isfinite(min_prominence) or min_prominence < 0:
        raise ValueError("min_prominence must be finite and nonnegative")
    if isinstance(min_separation, bool) or not isinstance(min_separation, int) or min_separation < 1:
        raise ValueError("min_separation must be a positive integer")

    candidates = []
    cursor = 0
    while cursor < len(samples):
        if samples[cursor] is None:
            cursor += 1
            continue
        run_start = cursor
        while cursor < len(samples) and samples[cursor] is not None:
            cursor += 1
        run_end = cursor - 1
        index = run_start + 1
        while index < run_end:
            plateau_end = index
            while plateau_end + 1 < run_end and samples[plateau_end + 1] == samples[index]:
                plateau_end += 1
            height = samples[index]
            if height > 0 and height > samples[index - 1] and height > samples[plateau_end + 1]:
                midpoint = (index + plateau_end) // 2
                prominence, left_base, right_base = _prominence(samples, index, plateau_end, run_start, run_end)
                candidates.append((midpoint, height, prominence, left_base, right_base, index, plateau_end))
            index = plateau_end + 1

    decision_by_index: dict[int, PeakDecision] = {}
    selected: list[int] = []
    for index, height, prominence, left_base, right_base, start, end in sorted(candidates, key=lambda row: (-row[2], -row[1], row[0])):
        if prominence < min_prominence:
            accepted, reason = False, "below_min_prominence"
        else:
            blocker = next((chosen for chosen in selected if abs(chosen - index) < min_separation), None)
            if blocker is None:
                accepted, reason = True, "selected"
                selected.append(index)
            else:
                accepted, reason = False, "within_min_separation_of:" + str(blocker)
        decision_by_index[index] = PeakDecision(index, height, prominence, left_base, right_base,
                                                start, end, accepted, reason)
    considered = tuple(decision_by_index[index] for index in sorted(decision_by_index))
    return PeakAnalysis(tuple(row for row in considered if row.accepted), considered)
