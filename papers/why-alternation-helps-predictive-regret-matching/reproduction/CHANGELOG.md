# Changelog

## Version 1.0.3 (December 24, 2026)

Further revisions addressing post-release review of version 1.0.1 (`doi:10.5281/zenodo.25585773`) and superseding the intermediate `1.0.2` draft:

- **Proposition 4 & Open Questions (`Decisive step`):** Made the alternating schedule timing explicit for the `mu = -1` flip-mode quadratic norm pump (`delta y_{t-1} = -delta y_t`), noting that same-time pairing would yield opposite signs and stating the interior no-truncation regime.
- **Theorem 3 (continuum extension):** Added the componentwise proof of the monotonicity inequality, the explicit truncation bound derivation (`r_4 = 0`, `||Delta_{t+1}||_2^2 <= 2`, `||r||_1 >= 5/2`), and the explicit `lambda < 1/2` divergence adaptation.
- **Section 1 & Abstract:** Resolved the alternating schedule sentence conflict by specifying `ell_Y^(t)` relative to `y^(t-1)` and unified Abstract `t >= 1` to `t >= 2`. Added `irreducible mod 11` justification for the quartic.
- **Reproducibility & `verify_prm_separation.py`:** Fixed the sign in the Jury boundary identity line (`(1-a0^2) + (a1-a0*a2)`), enforced `require(lhs == 2*(1+4*lam), "JURY_BOUNDARY_IDENTITY")`, updated stdout labels to reflect sampled-point identity checks honestly, and fixed docstring denominator `10^15 -> 10^180`.
- **References & Open Questions:** Added Farina et al. (NeurIPS 2023, `arXiv:2305.14709`) and Li & Huang (2026, `arXiv:2611.36410`), tightened Cai et al. description, and cited the public December 2026 counterexample repository by Nguyen, Anagnostides, Zhang, and Sandholm when restating the open problem.

## Version 1.0.2 (December 24, 2026)

Revisions addressing an issue found in post-release review of version 1.0.1 (`doi:10.5281/zenodo.25585773`):

- **Theorem 1 proof (Part 2), Table 1, and `verify_prm_separation.py`:** Corrected the quadratic drift constant from `< 4` to `<= 6` using the exact alternating bound `|z(x^(t)-u)| <= 3M/S_X`, `|z(y^(t)-u)| <= (1+6*sqrt(3)/S_X)*M/S_Y`, and `|z(y^(t-1)-u)| <= 2M/sqrt(3)` (giving exact rational upper bounds `C_drift_X < 5.5265 < 6` and `C_drift_Y < 3.4104 < 6`). Updated the verifier check (`ALT_CDRIFT_LT_6`) and cumulative drift bound to `< 0.002250 < 0.003` (computed max `0.0022493`). All other theorem statements, the 20-step contraction (`< 0.4834878`), and `R^(81)` remain unchanged.
- **Metadata:** Bumped version to `1.0.2` (`Previous version: doi:10.5281/zenodo.25585773`; `v1.0.0: doi:10.5281/zenodo.25545564`; Concept DOI: `doi:10.5281/zenodo.25545563`) and added `license: "CC-BY-4.0"` to `CITATION.cff`.

## Version 1.0.1 (December 24, 2026)

Revisions addressing issues found in post-release review of version 1.0.0 (`doi:10.5281/zenodo.25545564`):

- **Theorem 2(2) and proof:** Corrected the `lambda = 0` eigenvalue statement (`0` is always an eigenvalue; the remaining two solve `mu^2 + (alpha^2 - 2) mu + 1 = 0`, lying on the unit circle for `R >= sqrt(3)/2` and real with one root of modulus `> 1` for `R < sqrt(3)/2`).
- **Abstract and Theorem 2(1),(2):** Restated the Schur-Cohn criterion explicitly as linear stability at frozen scale `R`, noted the neutral scale direction, and clarified that `R = R_crit^Alt` is not decided by linearization.
- **Theorem 1 proof (Part 2), Table 1, and `verify_prm_separation.py`:** Fixed the alternating recursion indexing to `Z^(t) = (z_X^(t), z_X^(t-1), z_Y^(t))^T` with `S_Y^(t) = 2 R_Y^(t+1) - R_Y^(t)`, aligned the verifier's final triple to `Z^(81)`, and updated all bounds with outward rounding (`||Z^(81)||_inf < 0.000743`, 20-step norm `< 0.48349`, cumulative drift `< 0.001262`).
- **Section 1 algorithm definition:** Clarified the alternating-play row-first initialization (`y^(0)` uniform before round 1).
- **Theorem 1 proof (Part 1):** Corrected parity of the alternating prediction steps (`p_1 < 0` at odd steps `t >= 41`, `q_2 < 0` at the following even steps).
- **Abstract and Introduction:** Clarified that in simultaneous play only the cumulative regrets of the three active actions remain positive (prediction vectors truncate one active action at every cycle step; action 4 truncates at every step).
- **Proposition 4 and Open Questions:** Stated the common-profile hypothesis in Proposition 4 and narrowed the `Decisive step` remark in Open Questions to match what Proposition 4 proves.
- **Metadata and header:** Added both website URLs, version/date line, previous-version and Concept DOI (`10.5281/zenodo.25545563`), and cleaned PDF metadata keywords.
