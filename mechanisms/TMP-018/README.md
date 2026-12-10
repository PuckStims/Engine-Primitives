# TMP-018 / TMP-024 — inspectable peak decisions

This directory holds a standalone **experimental reference** for positive-residual peak detection and a considered-candidate diagnostic trace. It implements useful subsets of TMP-018 and the later TMP-024 concept. It does **not** reproduce the historical peak-window engine: window boundaries, zero-crossing segmentation, signal contributor linkage, gradients, lifecycle classification and historical numeric parity remain unverified or absent.

`analyze_peaks(values, min_prominence=0, min_separation=1)` accepts a finite numeric series with optional `None` gaps. Each gap splits the series. Only positive interior maxima are considered; run endpoints are excluded. Flat peak plateaus use their lower midpoint. Prominence is peak height minus the greater of the left and right minima reached before a greater-or-equal point or the run boundary. Candidates below the threshold remain in `considered` with a rejection reason. Remaining candidates are selected greedily by descending prominence, descending height, then ascending index; too-close candidates retain the selected blocker index. `accepted` is ordered by source index.

This reference deliberately keeps rejected candidates visible. `None` is missing data, not a zero signal. A zero-valued sample is valid and can form a prominence base. All thresholds and spacing are caller inputs; no domain scale or predictive interpretation is built in.

Run independently: `python -I test_reference.py` from this directory. It imports only the Python standard library and can be copied elsewhere without EnginePrimitives.

The prominence scan is at most `O(N²)` in this simple reference, and sorting candidates is `O(P log P)` for `P` peaks. Tests cover prominence, separation, plateau selection, ties, missing gaps, nonpositive values, boundaries, invalid/nonfinite inputs, and rejection reasons. These synthetic tests establish the stated algorithm, not empirical event-detection accuracy.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved. No open-source license has been granted.
