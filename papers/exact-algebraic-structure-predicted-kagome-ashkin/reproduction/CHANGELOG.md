# Changelog

## Version 1.0.1 (2026-12-24)

- Post-release review fix (Theorem 5.1(2), `src/KagomeAT.lean` `thm5`, `src/verify_kagome_at.py` G7): replaced the weak inequality `3 * 125^2 < 691^2` (corresponding to `81/25`) with the exact equivalent certificate `1875 < 3481` (`3 * 25^2 < 59^2`, equivalent to `(8 + 5*sqrt(3))/11 < 9/5`).
- Post-release review fix (Table 1 and Section 5): corrected honeycomb branch slopes from normalized `R = -(c/w)(dw/dc)` to `dK/dJ = tau * R` with `tau = sqrt(9 - 5*sqrt(3)) ≈ 0.582877` (`≈ -0.583, -2.453, -40.592`).
- Post-release review fix (Section 6 and `src/KagomeAT.lean`): scoped the Lean 4.35 description to the integer-cleared certificates actually proved in `KagomeAT.lean` and fixed the sign typo in the `thm4` comment.
- Post-release review update (Section 2): added one-prime irreducibility certificates (`M_12` irreducible mod 29; `P_norm` with `sqrt(3) -> 4` irreducible mod 13), proving minimality over `Q` and `Q(sqrt(3))`.
- Post-release review update (Section 1, Section 5, Abstract, metadata): defined `x_P4` and the triangular/honeycomb branches explicitly, added `(J_tp, K_tp)` brackets and physical-root exclusion note, credited the `10^-4`–`10^-5` deviation to Jacobsen–Scullard (2012), added `transoperability.org`, `Concept DOI`, previous version v1.0.0 (`doi:10.5281/zenodo.25580519`), cleaned PDF keywords, updated `CITATION.cff` (`version: "1.0.1"`, `license: "CC-BY-4.0"`, placeholder `doi: "10.5281/zenodo.25614989"`), and removed the stale `(placeholder)` line in `README.md`.

## Version 1.0.0 (2026-12-24)

- Initial release analyzing the exact algebraic structure of the predicted isotropic kagome Ashkin-Teller equal-distance boundaries (Peng et al., `arXiv:2612.07099v1`, Eq. (18)).
- Added concurrency identity `3 G_02(x) = 2 G_12(x)`, monic irreducible sextic `P_norm(x)` over `Q(sqrt(3))`, and monic irreducible degree-12 integer norm `M_12(x)`.
- Added global integer sum-of-squares positivity certificate for `Delta_02(x)`, universal `K`-shift profile `U(x)`, exact Kramers-Wannier duality check (Eq. (12) <-> Eq. (14)), classical Syozi (1951) and Wu (1979) limit rechecks, unified three-lattice triple-point ordering `x_tp < x_P4 < y_tp`, and slope-jump analysis.
- Included pure-rational verifier `src/verify_kagome_at.py` (52/52 checks), `sympy` cross-check `src/tp16.py`, and pure-`Init` Lean 4.35 formalization `src/KagomeAT.lean`.
