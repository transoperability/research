# Changelog

## v1.0.1 (2026-12-22)

Following post-release review of v1.0.0:

- Narrowed **Theorem 1** and its proof to match the exact coverage of `verify_h149.py`: the 50 jump pairs `(m_o - 1, m_o)` in `J_50` and the starting boundary `(6, 2)`, explicitly stating that interior admissibility and next-gap clearance for `k+1` are tested at the left endpoint, midpoint, and right endpoint of each window (full interval `[8, 16]` at `(6, 2)`).
- Added **Conjecture 1** for the intermediate non-jump orders `6 <= m <= 1125`, maximality over all `k > k^*(m)`, and non-decrease of `o(m)`.
- Updated **Table 2** scope entries for `Thm1_50_transition_windows_exact`, `Thm1_next_gap_clear_and_start_boundary`, and `Thm1_51_plateau_offset_formula` to reflect the 50 jump pairs and `m = 6`.
- Relabeled the sextuple-121 / period-145 forecast from Corollary 1 to **Conjecture 2**.
- Clarified **Table 1** row `o = 40` Note (`New max width 13 (prior 12)`) and noted in **Theorem 3** that the `41/41` sign biconditional is an observed finite relation on the certified tail rather than an analytical derivation.
- Updated metadata (`CITATION.cff`, `README.md`, `main.tex` date/version) to `1.0.1`. `verify_h149.py` and `fig1_h149.png` are unchanged from v1.0.0.

## v1.0.0 (2026-12-21)

- Initial release.
