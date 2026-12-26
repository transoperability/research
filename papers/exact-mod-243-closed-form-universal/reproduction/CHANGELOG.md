# Changelog

## 1.0.0 — 2026-12-19
- Initial release.
- Proved exact all-order mod-243 square-root and perturbation law using `S_5 = 7595/16` (Theorem 1).
- Proved exact middle-term congruence `delta_tilde_{3m+1} == 3(2m-1)b_{m-1} (mod 9)` and universal vanishing for `m != 1 (mod 3)` (Theorem 2).
- Fixed exact valuation triple `(3, 4, 3)` for all excess-4 blocks `m = 243q'+41` (`q' in {0,1}_3^*`) and `(3, >=5, 3)` for all `t >= 5` (Corollary 3).
- Added standalone read-only verifier `verification/verify_mod243_exc4.py` (`166/166` checks, 4-way clean-room identical).
