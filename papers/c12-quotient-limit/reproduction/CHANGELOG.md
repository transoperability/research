# Changelog

## 1.0.1
- Scoped title, abstract, theorem, and remarks to accurately state that the pure-integer verifier individually certifies 13 limiting even-parity Morse-perfect witness modes (`untwisted: 12 [4,4,4]`, `half_twist: 0 [0,0,0]`, `point_inv: 1 [0,0,1]`) across the three grids `(6,4)`, `(7,3)`, `(7,4)` and three seams; noted explicitly that exhaustive completeness certification over all 129 quotient modes and quantitative Kato/Davis-Kahan gap bounds remain open.
- Added self-contained model definitions for `sigma` on each variant (`untwisted`, `half_twist` with orders `2,7,7`, `point_inv` with order `2`), tabulated `w_h`/`w_v` ranges, and the exact identity `Delta L_z psi = 0` on `ker(L_{z,sigma})`.
- Replaced "L_bar restricted" with the orthogonal projection `P L_bar P psi = lambda_0 psi`, refined `T_{m,k} x_sigma C_{12}` in the title, updated the `point_inv` twisted-band eigenvalue estimate (`6.84 x 10^6`) and mode 2 value (`lambda_0 ~ 20290.92`, `mu_int = 243491`).
- Cited `DavisKahan1970`, `Forman1998`, `Kato1995`, and the companion twisted-band paper (`doi:10.5281/zenodo.25614081`) in the body text.
- Hardened `evidence/verify.py` with strict CLI rejection (unknown flags exit `2`), `--negative` and `--tamper` modes (exit `1`), and an in-run witness-tamper negative control (`WITNESS_TAMPER_REJECT=PASS`).
- Updated author block with `www.transoperability.org`, replaced branding PDF keywords with topical keywords, updated `CITATION.cff` to `type: article` without `date-released` or unminted version DOI.
- Metadata note for repository deposit: previous live record metadata contained a typo `sigma3-Quotient Operator`; the canonical title uses `sigma-Quotient Operator`.

## 1.0.0
- Initial release (`doi:10.5281/zenodo.25614050`) studying the `w_{z,base} -> infinity` even-parity limit of 3D Morse-perfect modes on `T_{m,k} x C_{12}` over `(6,4)`, `(7,3)`, and `(7,4)`.
- Pure-integer verification of 13 lexicographic-limit witnesses (`untwisted: 12 [4,4,4]`, `half_twist: 0 [0,0,0]`, `point_inv: 1 [0,0,1]`).
