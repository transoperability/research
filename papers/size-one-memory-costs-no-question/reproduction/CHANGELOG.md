# Changelog

## 1.0.1 — 2026-12-16
- Elevated the decided no-repeat AB games from 13 to 14 by integrating the $(5,5)$ permutation game ($120$ codes, $s = u = 6$): added the explicit $163$-entry size-one strategy table `verification/crosscheck/perm55_table.csv` (SHA-256 `5f4c16b03310fa2154da7ffe0bc4c916e453a2f928cc7c7e062e7670c36a61ac`), the solver-free verifier `verification/crosscheck/verify_perm55.py` (exhaustive depth-5 bitmask lower bound + full 120-secret replay, 0 `assert` statements), and `witnesses/RUN_PERM55.log`, updating Title, Abstract, Section 1, Section 3, Table 1, Proposition 6, Section 5, Section 6, and Appendix A in `paper/main.tex`.
- Corrected `JPAB` (`arXiv:1306.1713`) attribution across `paper/main.tex` (`u = \mathrm{abb}(2,c) = c` for $c \ge 2$, giving $s = u = c$ for all $c \ge 3$ when combined with Lean 4 Theorems `thm:lean` and `thm:legal`), and clarified Appendix A.5 (`Predictions`).
- Merged `viable`, `validState`, `legal_step`, `Asked`, `legal_questions`, and `#print axioms legal_questions` into `verification/crosscheck/PeczarskiV12AB2cTheorem.lean` and compiled under Lean 4.35.0 (`-DwarningAsError=true`) with zero `sorry`.
- Updated manuscript metadata (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, project URLs, common keywords, `Use of AI tools.`), added `CHANGELOG.md`, `CITATION.cff`, and `RUN_RECORD.md`, standardized `negative_control=4/4` across logs, and removed the shell wrapper `run_all_17.sh` in favour of direct `game.py` invocations and zero-argument standard-library Python verifiers (`verify_independent_minimax.py`, `verify_perm55.py`).

## 1.0.0
- Initial Zenodo release (`doi:10.5281/zenodo.24988949`).
