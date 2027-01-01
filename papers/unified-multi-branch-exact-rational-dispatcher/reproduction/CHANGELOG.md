# Changelog

## 1.0.1 — 2027-01-02
- Following post-release review, restricted Theorem 1 to the right-branch domain `L in (0, 1/2]`, `d in (0, 2LR)` with explicit `REFLECT_TO_RIGHT_BRANCH` routing for `L > 1/2` (counterexample `(4/5, 1/5, 16/175)` with `mu_3 = -384/6125` previously rejected by `EXCEEDS_V2PT_R`), renamed `INFEASIBLE_MAD` to `OUTSIDE_OPEN_MAD_DOMAIN`, and clarified `EXCEEDS_V2PT_R` means outside the right-branch domain.
- Proved `S_L = R^2 + 4LR - 2d > R^2 > 0` and `D(v_2pt^R) = A^2`, identifying 3 unreachable defensive guards (`BELOW_KINK_GUARD`, interior `EXACT_KINK_CONTACT`, `LEFT_CLIPPED_SL_NONPOS`) and reducing the partition to 11 reachable mutually exclusive classes.
- Added contact witnesses `EXACT_LEFT_CONTACT` `(1/5, 3/10, 27/200)` and `EXACT_EDGE_CONTACT` `(1/5, 6/25, 3/50)` to Table 1 and the verifier.
- Replaced the Theorem 2 unimodularity sketch with componentwise denominator minimality, moved the unproven truncated-interval semiconvergent claim to Open Question 4, added classical citations (Krein & Nudel'man 1977; Khinchin 1964), removed the unconditional `U < 1` claim, and explained `P(v) < 0 <=> s < s_e`.
- Upgraded `verify_mmv_dispatcher.py` to `23/23` checks (removed unused `math.isqrt`, fail-closed CLI, real `--negative` guard bypass, exact witness value checks, 30/30 Gift-A identities, and exhaustive denominator minimality on all `924/924` certified sweep points).

## 1.0.0 — 2026-12-19
- Initial complete manuscript and exact rational dispatcher verifier covering the 1,230-point five-mean, six-MAD sweep.
