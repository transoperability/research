# Changelog

## 1.0.4 (2027-01-02)
- **Davis-Kahan homogeneity & sin(theta) justification (Abstract, Section 3)**: Corrected the Abstract statement for `8||r||_2^2 < gamma_0^2 d_min(v)^2` to state that both sides are homogeneous of degree `2` in `v` (and degree `6` after clearing denominators with `||v||_2^4` as in Theorem 1), and added the explicit `sin(theta) <= ||r||_2 / (gamma_0 ||v||_2)` justification using the unique bracketed eigenvalue and `mu in [lo + gamma_0, hi - gamma_0]`. Clarified `per seam family` for the `873` nonconstant modes in the Abstract and harmonized Section 3 wording (`norm2*norm2` factor, degree `6` in `v`).
- **Explicit Laplacian definition (Section 1)**: Added the vertex set `(z,i,j) in Z_12 x Z_m x Z_k` and exact edge weight formulas `w_h[i][j] + 13z + 3i` and `w_v[i][j] + 17z + 5j` matching `evidence/verify.py`, noting that the integer tables `w_h, w_v` are stored in `witnesses/c12_twisted_fiber_1e8_witnesses.json`.
- **Table 1 caption & bibliography titles**: Corrected Table 1 caption from `Five-order-of-magnitude` to `Four-order-of-magnitude` (`10^4` to `10^8`). Updated references `H18`–`H20` to their exact Zenodo deposited titles and added the `H18` version DOI (`10.5281/zenodo.25788933`) alongside Concept DOI `10.5281/zenodo.25507205`.
- **Version metadata reconciliation**: Removed the unminted self-DOI line from page 1, `README.md`, and `CITATION.cff`; moved `1.0.3` (`10.5281/zenodo.25774700`) to previous versions; removed the trailing slash from `https://www.transoperability.com`; updated cover date to January 2, 2027. Note: the `v1.0.3` changelog entry below previously misstated degree `6` for the un-cleared Abstract inequality and claimed the unminted self-DOI was omitted, whereas the deposited `v1.0.3` PDF/README/CITATION.cff did print `10.5281/zenodo.25774700` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- Verifier (`evidence/verify.py`) and witness archive (`witnesses/c12_twisted_fiber_1e8_witnesses.json`) remain byte-identical to `v1.0.2` and `v1.0.3`.

## 1.0.3 (2026-12-30)
- **Artifact record reconciliation**: Recorded exact compiled `v1.0.3` file sizes and SHA-256 digests programmatically in `RUN_RECORD.md`, `README.md`, and `SHA256SUMS`; separated prior deposited `v1.0.2` released bytes/hashes (`129,775` / `18,071`) under Prior Deposited Version Reference in `RUN_RECORD.md`.
- **Davis-Kahan derivation & margin**: Added the explicit constant-8 derivation (`8||r||_2^2 < gamma_0^2 d_min(v)^2`, both sides homogeneous of degree 6 in `v`) in the Abstract and noted the minimum margin across all 27 witnesses (`10^{23.64}x` at `(7,3)` untwisted idx `1`) in Section 3.
- **Open Question & F2-perfection**: Updated the Open Question per post-release review to ask for an exhaustive upper-bound certificate over all `873` nonconstant modes of each seam family (not first-harmonic bands alone). Clarified in the Abstract that under point inversion the mapping torus has rational Betti numbers `(1,1,1,1)`, so `(1,3,3,1)` is `F_2`-perfect only.
- **Bibliography DOIs & terminology**: Added `H17` version DOI (`10.5281/zenodo.25543401`) alongside its Concept DOI (`10.5281/zenodo.25397669`), `H19` DOI (`10.5281/zenodo.25615155`, Concept `10.5281/zenodo.25615154`), and `H20` DOI (`10.5281/zenodo.25736662`, Concept `10.5281/zenodo.25509341`). Changed `spectral half-gaps` to `bracket margins`, clarified `--negative` execution scope, fixed `pdftitle` to `100000000`, removed the trailing slash from `https://www.transoperability.com`, omitted the unminted `v1.0.3` own-version DOI, and moved `v1.0.2` (`10.5281/zenodo.25737659`) to previous versions.
- Verifier (`evidence/verify.py`) and witness archive (`witnesses/c12_twisted_fiber_1e8_witnesses.json`) remain byte-identical to `v1.0.2`.

## 1.0.2 (2026-12-29)
- Corrected the Davis-Kahan inequality exponent in both the theorem statement and `evidence/verify.py` from `||v||_2^6` (`norm2 * norm2 * norm2`) to the true degree-4 bound `||v||_2^4` (`norm2 * norm2`).
- Refined all 27 witness integer eigenvectors in `witnesses/c12_twisted_fiber_1e8_witnesses.json` from scale `10^11` to `10^30` so all 27/27 pass the exact degree-4 Davis-Kahan check with `> 23` orders of magnitude of margin; expanded `min_edge_diff_c12` to check all 26 nonzero neighbor offsets.
- Defined `d_min(v)` and `gamma_0` explicitly in the Verification Summary alongside the Neumann/Weyl symbols (`rl_sq`, `e_sq`, `y_sq`, `min_d`), removing undefined Frobenius-norm shorthand.
- Added the exploratory full-spectrum census sentence to Section 3, clarified the near-kernel mode `(7,4):{2}` (`mu ≈ 20,291`) in the Abstract, marked intermediate `15M-50M` rows with `*` in Table 1, and updated H17/H18 Concept DOIs (`10.5281/zenodo.25397669`, `10.5281/zenodo.25507205`).
- Fixed `pdftitle` to `wz,base=100000000` (eliminating `hyperref` warning), updated cover date to December 29, 2026, removed trailing slash on author website URL, moved v1.0.1 (`10.5281/zenodo.25696834`) to Previous versions, and omitted the unminted own-version DOI for v1.0.2.

## 1.0.1 (2026-12-28)
- Post-release review revision clarifying that the 27 certified witnesses establish lower bounds (`>= 12`, `>= 8`, `>= 7`) with `861/865/866` unexcluded modes per family; removed exact-count, strict-ordering, and plateau-lock overclaims.
- Added the exact cubical lower-star Morse rule definition (Robins-Wood-Sheppard 2011, Forman 1998), distinguished it from the full-span PL rule (Grunert-Kuhnel-Rote 2023), and cited Davis-Kahan (1970).
- Clarified that normalized Rayleigh quotients (`mu / wz_base`) are computed from the stored witnesses (verifier certifies brackets, not quotients), noted the single fixed `r=1` orbit on `(7,3)` under point inversion, downgraded finite-coupling perturbation language to "consistent with", and marked `15M-50M` rows as unarchived exploratory checks.
- Stated the Neumann/Weyl inertia criteria (`4*rl_sq < S^4` and `16*y_sq^2*e_sq < (S^2*min_d)^2`, `S = 2^120`) explicitly in the Verification Summary.
- Added `mode_idx + 1` mutation rejection negative control (`--negative`, exit 1) and strict CLI argument parsing (unknown args exit 2) to `evidence/verify.py`.
- Updated H17-H20 bibliography notes, corrected `(8,3)` to `r=2` in the Open Question, included orbit/band dimensions (`24/6/8`, `24/20/28`), and standardized A4 layout, signature, keywords, and `CITATION.cff`.

## 1.0.0 (2026-12-22)
- Initial release extending the C12 coupling continuation to `wz_base = 100000000` across `(6,4), (7,3), (7,4)`.
