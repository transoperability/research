# Changelog

## 1.0.4 (January 1, 2027)

- Replaced the omitted-replay note in `RUN_RECORD.md` §3 with the verified full dual-mode replay of `evidence/verify.py` (`python3 -I -B` and `python3 -I -B -O`, both exit `0`, empty `stderr`, byte-identical 2,308-byte `stdout`, SHA-256 `70aa89f7f94a3bfa1c223b7be2a4da92126a309046998ea63647a5faa69d58e6`, ending `OVERALL=PASS`).
- Added the one-line derivation in Section 1 explaining why the point-inversion mapping torus has rational Betti numbers `(1,1,1,1)` and `F_2` Betti numbers `(1,3,3,1)` (`sigma` acts on `H_1(T^2)` as `-I`, the identity over `F_2`) while the half-twist `s` is a translation homotopic to the identity (rational Betti numbers `(1,3,3,1)`).
- Qualified the collapse statement in the abstract as numerical (`collapse numerically to 4/873`, pending an upper-bound certificate) and tightened Open Question 3 to state `a 6->7 change occurs in (2x10^7, 3x10^7]` and that the `10^12` float64 sweep for modes `14` and `15` lies beyond the documented `10^9` range of the bundled script and is uncertified.
- Updated the AI-use disclosure paragraph to the standardized wording immediately before References.
- Synchronized `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `SHA256SUMS` to exact compiled bytes (`c12-ultra-stiff-collapse-1.0.4.pdf`: 120,593 bytes, SHA-256 `cbdd44fa8c163bffc9bfd4a306eae11719ce2ba955194eb93e5534a24b7b8217`; `c12-ultra-stiff-collapse-1.0.4.tex`: 18,629 bytes, SHA-256 `f18802203b5803f9dd58c63eaa99b361f563f71dd735ab4786d4ab4809d2497f`). Moved v1.0.3 (`10.5281/zenodo.25772360`) to previous versions and omitted any unminted v1.0.4 self-DOI.

## 1.0.3 (December 30, 2026)

- Synchronized `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `SHA256SUMS` to exact packaged bytes and SHA-256 digests (`c12-ultra-stiff-collapse-1.0.3.pdf`: 119,899 bytes, SHA-256 `c5e52a6536d660443f51a3cc69b65f9275b2e3ddb5dcdfd63e161ca79fc7ec0d`; `c12-ultra-stiff-collapse-1.0.3.tex`: 18,145 bytes, SHA-256 `8e5779b11d1c2d0a5aa843cb48a95058d27522489d583517c0b070bed4bf4b25`).
- Removed the uncertified `6 -> 0 certified` phrasing in the proof of Theorem 1: now states that no half-twist witness is listed on `(6,4)` at `10^6` (`6` certified at `10^5`; empty in the exploratory sweep, which is not a certificate).
- Clarified the coefficient field in Section 1 for the point-inversion mapping torus: rational Betti numbers `(1,1,1,1)` and `F_2` Betti numbers `(1,3,3,1)` (`F_2`-perfection only).
- Tightened the Davis--Kahan inequality constant from `8` to `4` in Theorem 1, its proof (adding the explicit bracket-to-gap sentence), and `evidence/verify.py`, halving the maximum `LHS/RHS` ratio across all 20 witnesses to `2.298e-29` (`(7,4)` untwisted, mode `3`).
- Made `evidence/verify.py --negative` fail-fast (runs the `10x` scale-invariance mutation check directly before the 20-witness loop, exiting `1` in ~0.1s).
- Updated Open Questions 3 and 4 with the extended exploratory sweep (`12/8/7` at `3e7`, `5e7`, `1e8`, and `1e9`; transition interval `(2e7, 3e7]`; untwisted constant `12` across `[10^4, 10^9]`), noted numerical profile `(1,3,3,1)` for `(6,4)` point-inversion modes `14` and `15` at `10^12`, and updated `evidence/exploratory_sweep.py` docstring accordingly.
- Updated cover date to December 30, 2026, moved v1.0.2 (`10.5281/zenodo.25728969`) to previous versions, omitted any unminted self-DOI, and removed trailing slash and non-clickable link macro from page 1.

## 1.0.2 (December 29, 2026)

- Fixed the scale-invariance exponent in the Davis--Kahan inequality from `||v||_2^6` (`norm2 * norm2 * norm2`) to `||v||_2^4` (`norm2 * norm2`) in both the manuscript and `evidence/verify.py`.
- Regenerated all 20 witnesses in `witnesses/c12_ultra_stiff_1e6_witnesses.json` at integer eigenvector scale `10^30` via exact residual inverse-iteration polish (keeping `lo`, `hi`, and `gamma0` unchanged); all 20/20 pass the exact Davis--Kahan bound (`max LHS/RHS = 4.595e-29`), bracket-margin checks, and `(1,3,3,1)` lower-star link Morse counts for both `+v` and `-v`, with unchanged 26-neighbor `d_min` minima (`>= 1.41e21`, `>= 6.56e21`, `>= 6.27e20`).
- Added a `10x` scale-invariance check, `--negative` flag (exiting `1` when testing the broken `norm2^3` exponent), and unknown-flag rejection (`exit 2`) to `evidence/verify.py`, and updated its docstring to state lower-bound qualification explicitly.
- Updated `evidence/exploratory_sweep.py` to accept optional `wz` arguments on `sys.argv` and flush per line.
- Qualified the Abstract and Section 1 wording (`exploratory three-way tie`, `after its peak`, `certified witness lower bounds`), clarified what `perfect` means for the point-inversion mapping torus (`(1,3,3,1)` profile-matching count vs. Betti `(1,1,1,1)`), added `DavisKahan1970` and `Forman1998` citations, fixed the H17/H18 and page-1 predecessor Concept DOIs (`25397669` and `25507205`), and updated Open Question 2 (`12/8/6` at `2e7`, `12/8/7` at `1e8` and `1e9`).
- Synchronized `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `SHA256SUMS` to exact compiled bytes and SHA-256 digests; omitted unminted version 1.0.2 self-DOI.

## 1.0.1 (2026-12-28)
- Post-release review revision of version 1.0.0 (`doi:10.5281/zenodo.25509303`).
- Qualified all `wz_base = 1000000` count claims across the Abstract, Theorem 1, Table 1, Table 2, `README.md`, and `CHANGELOG.md` as **certified lower bounds** (20 witnesses; no exhaustive upper-bound certificate ruling out unlisted modes, in particular the empty `(6,4)` half-twist cell), paired with the exploratory all-mode sweep totals (`12/4/4`).
- Corrected the page-1 Concept DOI line to display this paper's Concept DOI (`10.5281/zenodo.25509302`), the previous public version (`1.0.0`, `10.5281/zenodo.25509303`), and the predecessor concept DOI (`10.5281/zenodo.24780883`) separately.
- Added explicit definitions of the horizontal/vertical/fiber edge weights, seam maps, 13-direction `d_min(v)` (with seam wrap across `z = 11 -> 0`), octahedron lower-star link Morse counts `(c_0, c_1, c_2, c_3)`, and eigenvalue bracket margin `gamma_0` in Section 1.
- Extended Table 1 through `wz_base = 10,000,000` with an exploratory `float64` all-mode sweep (bundled as `evidence/exploratory_sweep.py`, clearly marked not certified), narrowing the first half-twist drop below 12 to `(100000, 150000]` and showing the `1000000` drop is a local dip rebounding to `12/8/6` at `2000000` and `12/8/3` at `10000000`.
- Revised the Abstract and mechanism narrative to remove unsupported `O(10^-2)` and "exact product-like harmonics" phrasing, and clarified the scope of `NEGATIVE_CONTROLS` and `SHARPNESS`.
- Updated the cover date to December 28, 2026, switched to `T1`/`lmodern` fonts and `xurl`, formatted the 4-line `.com`-only author signature, omitted the unminted version 1.0.1 self-DOI, added `CITATION.cff` (`CC-BY-4.0`), and kept `evidence/verify.py` and `witnesses/c12_ultra_stiff_1e6_witnesses.json` byte-identical to v1.0.0.

## 1.0.0 (2026-12-22)
- Initial public version (`doi:10.5281/zenodo.25509303`) presenting 20 certified witness modes at `wz_base = 1000000` (`untwisted`: 12 `[4,4,4]`, `half_twist`: 4 `[0,2,2]`, `point_inv`: 4 `[1,1,2]`) using pure-integer scaled `LDL^T` inertia brackets (`S = 2^100`), Davis-Kahan bounds, and 3D octahedron lower-star link Morse counts `(1,3,3,1)` for both `v` and `-v`, verified in dual-mode replay.
