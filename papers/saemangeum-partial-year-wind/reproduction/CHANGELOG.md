# Changelog

## 1.0.2

- Reordered the presentation to foreground the identifiable partial-year scope, required August--December capacity factor (`26.76%`), and annual shortfall sensitivity (`365/153`, about `2.39x`), while streamlining the weighted-average and LCOE ratio derivations.
- Recomputed Example 4(2) directly from the exact observed partial-year capacity factor `125/528` (`(539/612) * (125/528) = 6125/29376`, about `20.850354%`), eliminating intermediate rounding from `23.7%`.
- Clarified exact period denominators (`1,156,320 MWh`, `671,616 MWh`, `484,704 MWh`), units, and reference baselines for `26.76%` (`+3.08` percentage points / `+13.03%` relative vs. `y_obs`) and `2.39x`, and tightened the separation of published estimates, algebraic bounds, and synthetic sensitivity inputs.
- Added the full affiliation homepages and required keywords to the manuscript header and PDF metadata, and expanded `evidence/verify.py` to check all updated rational identities.

## 1.0.1

Added an acknowledgement of the prior work that motivated this paper. Clarified the public verification labels and matched them to the reproducibility record. Refined the typography. The mathematical results are unchanged.

Version 1.0.0: initial release.
