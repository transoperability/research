# Run Record — Version 1.0.1

- **Date (UTC):** 2027-01-02
- **TeX Engine:** `pdflatex` (`pdfTeX-1.40.24`), 2x 3-pass deterministic build (`SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`)
- **Compiled PDF:** `main.pdf` — 8 pages, A4 (`595.276 x 841.89 pts`), 148653 bytes, SHA-256 `f7a3d9afe9b1ac81a13043274b370ab24258a4a88c80e5913f2a2af5f83c1bf8`
- **Log Audit:** 0 warnings, 0 overfull/underfull hboxes, 0 undefined references
- **Verifier:** `scripts/verify_zonotope_metricity.py` (pure `fractions.Fraction` / integer arithmetic; zero float literals, zero `float()` calls, zero `assert` statements)
- **Dual-Mode Parity:** `python3 -I -B` and `python3 -I -B -O` exit code 0 with byte-identical stdout
- **Negative & Invalid-Argument Tests:** `--negative` exit code 2; `--bogus` exit code 2

## Verifier Output
```text
=== Cut-Metric Zonotope Realization: Exact Rational Verification ===

[1] Minimal (n+1)-generator odd-cycle cut-lift zonotopes Z_{2k+1}(L) -> 2^-:
  n=5 (k=2, m=6, |det(H)|=2, L=100): P_1=203, P_2=404, T=404/203 (~1.990147) > Gini_par=5/3 [PASS]
  n=7 (k=3, m=8, |det(H)|=3, L=100): P_1=205, P_2=408, T=408/205 (~1.990243) > Gini_par=11/6 [PASS]
  n=9 (k=4, m=10, |det(H)|=4, L=100): P_1=207, P_2=412, T=412/207 (~1.990338) > Gini_par=19/10 [PASS]

[2] Full-dimensional even-cycle alternating cut-lift zonotopes Z_{2k}(L; alpha) (all m in Z_{2k}):
  n=4 (k=2, m=9, alpha=  1, L=100): rank=4, all 4 shifts R_m^2~3.979377 > Ptol^2(<=2.000000), target~4.000000 [PASS]
  n=4 (k=2, m=9, alpha=3/2, L=100): rank=4, all 4 shifts R_m^2~4.668099 > Ptol^2(<=2.690419), target~4.694444 [PASS]
  n=4 (k=2, m=9, alpha=  2, L=100): rank=4, all 4 shifts R_m^2~6.209270 > Ptol^2(<=4.234977), target~6.250000 [PASS]
  n=6 (k=3, m=13, alpha=  1, L=100): rank=6, all 6 shifts R_m^2~3.979475 > Ptol^2(<=3.000000), target~4.000000 [PASS]
  n=6 (k=3, m=19, alpha=3/2, L=100): rank=6, all 6 shifts R_m^2~4.668233 > Ptol^2(<=3.690438), target~4.694444 [PASS]
  n=6 (k=3, m=19, alpha=  2, L=100): rank=6, all 6 shifts R_m^2~6.209507 > Ptol^2(<=5.235062), target~6.250000 [PASS]
  n=8 (k=4, m=17, alpha=  1, L=100): rank=8, all 8 shifts R_m^2~3.979572 > Ptol^2(<=3.414214), target~4.000000 [PASS]
  n=8 (k=4, m=17, alpha=3/2, L=100): rank=8, all 8 shifts R_m^2~4.668366 > Ptol^2(<=4.104672), target~4.694444 [PASS]
  n=8 (k=4, m=17, alpha=  2, L=100): rank=8, all 8 shifts R_m^2~6.209741 > Ptol^2(<=5.649361), target~6.250000 [PASS]

[3] Exact R^4 closed-form formulas, IVT slice bracket, and diagonal invariance:
  alpha=  1, L=100: f_L(alpha/2)^2~0.251005 < alpha^2=1 < f_L(2*alpha)^2~3.983971 [PASS]
  alpha=3/2, L=100: f_L(alpha/2)^2~0.563380 < alpha^2=9/4 < f_L(2*alpha)^2~8.936169 [PASS]
  alpha=  2, L=100: f_L(alpha/2)^2~1.000000 < alpha^2=4 < f_L(2*alpha)^2~15.841151 [PASS]
  Verified P(D Z) == D P(Z) D on Z_5(10) (25 entries) and Z_4(100; 3/2) (16 entries),
  plus exact invariance alpha(D P D) == alpha(P) and R_m(D P D) == R_m(P) [PASS]

[4] Exact refutation of naive width-normalized metricity D_{ij} = P_{ij}/(w_i w_j):
  (a) 3D Tetrahedron T: Vol=1/3, w=[2, 3, 4], P=(1,2,3), D02=3/8 > D01+D12=1/3 (excess=1/24) [PASS]
  (b) 3D Zonotope Z_3^* (5-gen): rank=3, D02 - (D01+D12) = 9796979899/104050405030101 (~0.000094 > 0) [PASS]

[5] Exact verification of Huh's 5D non-Lorentzian polytope (Example 1.8):
  P_01=4, all other P_ij=1; 2x2 block trace=6, det=2 => eigenvalues 3+-sqrt(7)>0, -1, -1, -4 (not in Lor_5^+) [PASS]

ALL CHECKS PASSED.
```

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25878619
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file main.pdf was typeset again with its DOI: 148653 bytes, SHA-256 f7a3d9afe9b1ac81a13043274b370ab24258a4a88c80e5913f2a2af5f83c1bf8. SHA256SUMS lists the deposited bytes.
