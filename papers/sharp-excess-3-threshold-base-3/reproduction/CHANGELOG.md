# Changelog

## 1.0.0 — 2026-12-26
- Corrected Reference `[1]` (`arXiv:2612.24954v1`, E. Suleymanov) title to *Generic Identification of Finite Luce Mixtures from Menu Variation*.
- Abstract: removed `"from Suleymanov (2026)"` after the trisecant curve description.
- Introduction: clarified that the odd-cycle instance was introduced in our earlier notes `[2-5]`, motivated by the Luce-mixture identification problem studied by Suleymanov `[1]`.
- Verification notes: explicitly stated that `verify_exc3_threshold.py` takes equation (1) as input rather than re-deriving `y(sigma)` from the defining curve, and updated the script docstring to list `math` alongside `fractions, sys`.

## 1.0.0 — 2026-12-19
- Initial release.
- Proved exact base-3 iff characterization for `v_3(binom(2m, m)) = t >= 1` and `b_{m-1} != 0 (mod 3)` (Lemma 1).
- Proved four-step Wilson factorial-unit law for excess-3 blocks `m = 81q' + 14` (Lemma 2).
- Proved unconditional excess-3 persistence and exact mod-81 sign law `(-b_{m-1}, b_{m-1}, -b_{m-1}) (mod 3)`, establishing `e = 3` as the sharp threshold for the Kummer law (Theorem 3, Corollary 4).
- Added standalone Open Questions section and read-only verifier `verification/verify_exc3_threshold.py` (`314/314` checks, 4-way clean-room identical).
