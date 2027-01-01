# Changelog

## 1.0.1 (January 2, 2027)
Changes following post-release review of v1.0.0:
- Replaced the flawed mediant uniqueness sentence in the proof of Theorem 1 with the Farey gap argument (`F_{q-1}` consecutive terms `a/b < c/d`, `bc - ad = 1`).
- Added the 3-line derivation in Setup proving uniqueness of the positive root `v_e` of `P(w)`, realness of `s_e = sqrt(D(v_e))`, and the exact radical-free membership test for `r < U`.
- Defined `[ell^{CF}, u^{CF}]` (including rational `s` convention `[s, s]`) and `k_{grid}^*` explicitly in Theorem 2(3).
- Added the termination and correctness argument for accelerated Stern-Brocot search in Theorem 1(2).
- Added Corollary 3 providing closed-form interval-length denominator bounds `q^* <= floor(1/delta) + 1`, `q_ell^* <= floor(1/(s-A)) + 1`, and `q_u^* <= floor(1/(U-s)) + 1`.
- Added classical citations: Khinchin (1964) and Hardy and Wright (2008).
- Conditioned the abstract phrasing regarding large partial-quotient blow-up and measured `s - A` and `U - s` separately in the proof of Theorem 3.
- Stated the `3 x 5 x 39 = 585` sweep parameter grid explicitly in Corollary 4 and clarified `> grid 10^2` in the Figure 1 caption.
- Hardened `verify_mmv_optimal_pairs.py` with fail-closed CLI parsing (exit `2` on unknown/extra flags), `--brute` mode, and `SWEEP_GRID_585` check (`SUMMARY PASSED=14 FAILED=0`).
- Updated author block and cover date to the canonical 4-line format (`January 2, 2027`) and removed the self-DOI cover line pending version release (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- Expanded Open questions with branch-boundary jumps and numerator-sensitive objectives.

## 1.0.0 (December 19, 2026)
- Initial release establishing decoupled global optimality, decomposition with `r^*`, semiconvergent characterization, benchmarks, and 487-case certified sweep.
