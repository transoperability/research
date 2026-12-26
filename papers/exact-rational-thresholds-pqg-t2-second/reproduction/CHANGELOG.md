# CHANGELOG

## 1.0.0 (2026-12-17)
- Initial flagship manuscript resolving Open Problem 1 (§8) and Supplement Table SII of M. Nakata (`arXiv:2612.00908v1`, 2026) on M. B. Hastings's excitation set (`arXiv:2205.12325v3`, 2024).
- Exact rational thresholds: `243/19` (`e4 = 1`), `29/25` (`e4*`), `13` (7-mode / `e4 >= 29/25`).
- Archived pure stdlib Python verifiers, C99 checker, and Lean 4 formal proof scripts with SHA256SUMS.
- 1.0.0 (2026-12-17): Renamed verifier CLI flag the former short negative-control flag to `--negative-control` in `verification/verify_nakata_e4star_2925_5zero.py`, `paper/main.tex` (p. 4), `README.md`, and `RUN_RECORD.md`; mathematics unchanged.
- 1.0.0 (2026-12-17): Removed internal label from completeness-gate comment and failure message in `verification/verify_nakata_t2_threshold.py`; mathematics, PDF, and passing outputs unchanged.
