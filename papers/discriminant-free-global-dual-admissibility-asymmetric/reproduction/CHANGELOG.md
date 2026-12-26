# Changelog

## 1.0.2 (2026-12-20)
- Added Theorem 3 proving that the exact same three-point phase laws (B, S, C) uniquely maximize E[F(|Y|)] for every F in C^2([0,M]) with F''' > 0 on (0,M), including all absolute moments E[|Y|^p] (p > 2) and higher even central moments E[Y^(2k)] (k >= 3), resolving Open Question 5(i).
- Aligned displayed Page 1 version to Version 1.0.2 (clean version header on Page 1).
- Updated Reference [21] from pending preprint to published DOI 10.5281/zenodo.25432241.
- Extended `verify_mmv_discriminant_free.py` with exact rational Hermite-certificate verification across 833 laws (104 phase-seam inputs, 4,165 certificates at p=3,4,6,8,12) plus reversed-curvature negative control (`PASSED=13 FAILED=0` in `-I -B` and `-I -B -O`; `--negative` exits `2` with `5` failures).
- Placed Figure 1 after Table 1 (`[ht]`) for clean single-column A4 flow.

## 1.0.0 (2026-12-20)
- Initial release eliminating the cubic discriminant gate completely across all three regimes (B, S, C) of the asymmetric bounded fourth central moment problem.
- Proved universal regime (B) admissibility via strict monotonicity of `q_B(u)` on `[0, s]` and positive-shift factorization of `s * q_B(s)`.
- Proved universal regime (C) admissibility via dominance on `[0, s]` with `Delta_C > 0` and strict concavity `f''(u) < 12(s^2 - u^2) <= 0` on `[s, M]`.
- Added pure-rational verifier (`81/81` universal triples per regime, `1,881/1,881` interior sweep points).
