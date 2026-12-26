# Changelog

## 1.0.3 — 2026-12-14
- Expanded Section 3.1 to explain why freeing three more vertices in `X_N` for `C_23` raises the lower bound, to identify the nonnegative-coefficient polynomial monotonicity and exact `N`-term propagation across `S3a`, `S2a`, `S3h`, and `K4a`, and to separate the simultaneous `(-2, -1)` reduction in `(|X_A|, |X_D|)` from pure `eta` monotonicity.
- Added two-sided exact integer power brackets `q_n^{E_n} < M_n 10^{16 E_n} < (q_n + 1)^{E_n}` in Section 3 and `verification/verify_c23_monotonicity_and_decimals.py` (pure-integer AST-clean) to guarantee all three printed bounds through the 16th decimal place, and clearly separated BPZ's port/table/coset framework from the new beam-search recipes and `C_23` replacement witness.
- Aligned PDF metadata and visible `Keywords:` with `00_START_HERE` (2026-12-13), and recorded sandbox execution scope honestly (`cake_lpr` and Lean 4 not installed in sandbox).

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-02
- Appendix and Section 3: the CNF inputs of the two LRAT refutations were already in the archive; the text now says so, gives the cake_lpr replay command and the clause-to-edge correspondence, and corrects the file list. Results unchanged.
