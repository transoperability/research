# Changelog

## 1.0.3 — 2026-12-13
- Eliminated the `< 5,000` period-search cap in Section 6 (Theorem 4) by enumerating directly from all `356,224` allowable four-gear tuples `(f, s, a, b)` in `[12, 99]^4` sharing `f` with Saturn `(427, 442)` and Mars `(133, 284)` and sharing `a` with Mars (`46` `(f, a)` pairs across all `11` common fixed counts).
- Proved bidirectional completeness across all `36,039` distinct reduced ratios (`Pi, Y <= 9,801`, prime factors `< 100` automatic) and established the exact error ranking: Rank 1 `(315, 344)` with `E_1 = 3160/3822231 deg/yr`, Rank 2 `(6111, 6674)` via `(63, 97, 71, 94)` with `E_2 = 7693480/370756407 deg/yr`, and Rank 3 `(3381, 3692)` via `(49, 69, 71, 52)` with `E_3 = 5502920/205126397 deg/yr`.
- Separated the open/closed endpoints of the uniqueness threshold interval: `(E_1, E_2]` for strict `|eps_y| < tau` and `[E_1, E_2)` for non-strict `|eps_y| <= tau`.
- Added pure-integer/rational dual-mode verifier `verification/verify_gear_product_uniqueness.py` and updated PDF/CITATION.cff/README metadata (`B2AGI · TRANSOPERABILITY`, common keywords, both websites, blank `date-released`).

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
