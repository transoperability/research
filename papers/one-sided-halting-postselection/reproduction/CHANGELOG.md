# Changes

## 1.0.6 — 2026-12-24
Post-release review corrections (builds on v1.0.5, doi:10.5281/zenodo.25552011):
- `proof_files/postselection_nesting_proof.md`: added `SKETCHED` status banner and labeled Theorems 1--3 as `SKETCHED` proof sketches to match Appendix A.3 and `mapping_math_postselection.md`.
- `paper/main.tex`: updated Appendix A.2 file list from five to six files (adding `verification/verify_constant_block_v1.py`); completed Theorem `thm:const-block` (b) divergence direction for delta in [1/4, 1/2) and noted W_j, w_j > 0 in (a); clarified Lean `budget_strictly_lt_one` scope in Appendix A.1; sharpened Example `ex:bias` from `eps * s` to `eps * (1-eps)^l = eps^2 * s` and `B_+`; added `(corrected version)` to Aaronson et al. reference; aligned header metadata to v1.0.6.
- `README.md`, `RUN_RECORD.md`, `CITATION.cff`: unified version to `1.0.6` and marked older DOIs as previous versions.

## 1.0.5 — 2026-12-23
- Released as 1.0.5: version 1.0.4 was already published (10.5281/zenodo.25548140); this is candidate 1.0.4-rc2 under the next version number.
Post-release review corrections:
- Section 6: narrowed the opening depth-two `(H0, C0)` sentence so it no longer asserts the unproved lower bound `tt^{0'}(0'')`. The sketches of Appendix A.3 place the class below `Delta^0_3` and give `bigcup_n tt_n^{0'}(0'')` inside it; whether all of `tt^{0'}(0'')` is realized is open.
- `proof_files/postselection_nesting_proof.md`: removed the unproved `(H0, C_{eta_k})` reverse-inclusion clause from Theorem 2(b)3 (keeping the strict-slack clause), replaced the Section 4 superset with `bigcup_n tt_n^{0'}(0'')`, and aligned the open-boundary note.
- `proof_files/mapping_math_postselection.md`: marked claim `C2` as `SKETCHED` rather than `PROVED` and recorded that the `(H0, C_{eta_k})` reverse inclusion is open.
- Appendix A.2 expected output: included the three output lines of `verify_constant_block_v1.py`.
- `verification/verify_postselection_v1.py`: removed the unused disk-writing branch so the verifier is strictly read-and-print only.
- Metadata & replay cleanup: bumped version to `1.0.4`, added `type: article` and removed `date-released` in `CITATION.cff`, removed duplicate `pdfauthor` key in `paper/main.tex`, capitalized the start of a sentence in Section 1, and fixed Markdown backticks in `README.md`.

## 1.0.3 — 2026-12-15
A signed cancellation identity permits one-sided samples in a halting-postselection construction. The proof specifies the sampling and precision assumptions.

Verification scripts were replayed in normal and optimized modes.
