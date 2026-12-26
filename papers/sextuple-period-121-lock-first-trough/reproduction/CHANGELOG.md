# Changelog

## v1.0.1 (2026-12-22)

Following post-release review of v1.0.0:

- Narrowed **Theorem 1** to match the exact coverage of `verify_h151.py`: the 55 jump orders `m_j` in `J_55`, `m_j - 1`, and `m = 6` (111 orders total; window interior and `k+1` clearance tested at left endpoint, midpoint, and right endpoint; full interval `[8, 16]` at `(6, 2)`).
- Added **Conjecture 1** for all intermediate orders `6 <= m <= 1246`, maximality over all `k > k*(m)`, and non-decrease of `o(m)`.
- Updated **Table 2** scope entries for `Thm1_55_transition_windows_exact`, `Thm1_next_gap_clear_and_start_boundary`, and `Thm1_56_plateau_offset_formula` to match the 111 checked orders.
- Fixed the Abstract wording for `o = 55` so `c = 2800` explicitly refers to the pre-jump window `[2748, 2829]` (reset window is `[2784, 2798]`).
- Fixed the Discussion arithmetic (`1221 + 145 = 1366`, not `1367`), marked the trough-threshold drift as a possible interpretation, and noted in Theorem 3 that the `46/46` sign biconditional is an observed finite relation.
- Adjusted page-1 spacing (`\vspace{-0.65cm}` -> `\vspace{0.05cm}`) to keep the Zenodo link clear of the Abstract heading.
- Updated `CITATION.cff` and `README.md` to version `1.0.1`. `verify_h151.py` and `fig1_h151.png` are unchanged from v1.0.0.

## v1.0.0 (2026-12-21)

- Initial release.
