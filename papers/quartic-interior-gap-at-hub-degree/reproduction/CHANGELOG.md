# Changelog

## Version 1.0.1 (2026-12-24, revision after post-release review of v1.0.0)

Concept DOI: `10.5281/zenodo.25546386`
Previous version (v1.0.0): `10.5281/zenodo.25546387`

1. **Normalization constant alignment**: Aligned Section 1 and Table 2 caption with `verify_h124.py`: `C_i = sum_{d in D_i} (d - 1)`, so `C_1 = h + 2c - 2` and `C_2 = h + 2c - 1` (at `(8,14)`, `C_1 = 34`, yielding `R_1^(8,14)(3) = R_1^(8,14)(4) = 63/68`).
2. **Self-contained `h = 7` exact-maximum proof**: Added the exact `c = 2h` polynomial identities (`q_h^(1)(2h) = h(h^2 - 5h - 2) > 0` and `r_h^(1)(2h) = -2h(h+1)(h^3 - 4h^2 - 37h - 14) < 0` for all `h >= 9`, with `r_8^(1)(14) = 0`, `r_8^(2)(14) < 0`, and strictly weaker bounds for `D_2`) plus full `h = 6` certificate verification (`20/20`) in `verify_h124.py`.
3. **Proof of `a_hat = 4` minimum inside `h = 8` gaps**: Added exact check that for all seven gap pairs at `h = 8`, every non-constant coefficient of `P_i^(8,c)(u)` is strictly positive and `P_i^(8,c)(1) > 0`, proving `R_i(a+1) > R_i(a)` for all `a >= 4` (minimum at `a = 4`, and at `a = 3, 4` for the tie `(8,14)`).
4. **Metadata, certificate formula, and verifier CLI**: Corrected Concept DOI (`10.5281/zenodo.25546386`), added explicit `cert_poly` construction formula in Section 3, fixed heuristic `c^2` coefficient from `-h^2(h-1)c^2` to `-h(h-1)(h+4)c^2`, updated Open Question 1 with `h = 11` (`I_11 = {13..96}`, `r_11^(1) <= 0` on `{13..28}`), pruned non-topical `pdfkeywords`/`Keywords`, added `.org` URL on Page 1, narrowed Acknowledgments, and added strict CLI guard (`--bogus` exits `2`) plus `--negative` trap (`63/68 -> 63/67`, exits `1`) to `verify_h124.py`.
