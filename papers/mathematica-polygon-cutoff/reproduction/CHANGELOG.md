# Changelog

## 1.0.3 — 2026-12-16
- Released as 1.0.3: version 1.0.2 was already published (10.5281/zenodo.25243380); this is candidate 1.0.2-rc3 under the next version number.
- Clearly separated the three regimes in the Abstract, Section 1, Section 4, and Section 6: Lee's uniform baseline ($t \ge 156$), this paper's uniform threshold ($t \ge 79$), and the $26$ individually certified defects below $79$ (explicitly noting that the $26$ finite certificates do not cover the entire interval below $79$).
- Added Proposition 4 (Section 6) explaining the exact inequality transition at $t = 78$ versus $t = 79$.
- Added `verification/verify_boundary_78_79.py` and included `RUN_RECORD.md` in `SHA256SUMS`.
- Added `pdfauthor` and `pdftitle` to `\hypersetup` in `paper/main.tex` and recompiled `paper/main.pdf`.
- Standardized all verification control labels across `RUN_RECORD.md`, `inputs/PRESEAL.md`, `proof_files/mapping_polygon_cutoff.md`, and `verification/verify_polygon_cutoff.py` to neutral `positive_checks` / `boundary_checks` labels.
- Replaced `import math` with pure-integer Euclidean `int_gcd` in `verification/verify_polygon_cutoff.py` and `verification/verify_boundary_78_79.py`, and replaced `pathlib` `/` with `os.path.join` in `verification/check_strict_cover_encoding.py` (0 `ast.Div`, 0 `float`, 0 `assert`).

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-02
- First public release.
