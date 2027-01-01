# Changelog

## 1.0.4 (January 2, 2027)
- Replaced the float64 Weyl band-separation norm with an exact integer Gershgorin row-sum certificate (`||L_{xy}||_2 <= 2 max_i (L_{xy})_{ii} <= 81,624`, maximum diagonal entry `40,812` on `(14,4)`), exact `||L_{z,mod}||_2 <= 40`, and disjoint bands `q=0 < 81,664` and `q=1 > 6,733,170` (plus the hand-check bound `4(10,206+10,229)=81,740 < 82,000` for `m<=16, k<=5`). Removed the version-history remark `"among the eleven earlier grids"`.
- Added ten new exploratory float64 grids to the Open Question: paired failures `(12,5)`, `(12,6)`, and `(16,5)` (`(2,4,4,2)` for both `v` and `-v`); single sign-fragile failures `(20,4)` and `(18,5)`; and perfect quartets `(18,4)`, `(14,5)`, `(18,3)`, `(20,3)`, and `(22,3)`, with index law and gap prediction holding within 1% on all ten.
- Unified Table 2 caption to state explicitly that rows without an index annotation have count `(1,3,3,1)` for all four quartet modes under both `v` and `-v`.
- Clarified the order-preservation step in Lemma 2 (`sqrt(2)||v_hat -/+ u_hat||_2 < d_min(v)/||v||_2`).
- Qualified `E_y/E_x < 10^{-6}` as measured on certified grids in the Abstract and Section 1, tightened Abstract to 160 words, moved the AI-use section immediately before References, and omitted the unminted `1.0.4` own-version DOI prior to deposit.
- Corrected the `1.0.3` changelog and run-record wording to reflect that `1.0.3` printed its own-version DOI (`10.5281/zenodo.25776106`) on page 1 and in `CITATION.cff`.
- Retained `evidence/verify.py`, `evidence/explore_table2.py`, and `witnesses/c12_even_quartet_1e8_witnesses.json` unchanged from `1.0.3`.

## 1.0.3 (December 30, 2026)
- Corrected the quantitative Weyl band-separation statement to cover all fifteen tested grids with `||L_{xy}||_2 <= 82,000` (maximum `81,502` on `(14,4)`; `81,479` on `(10,4)` among the eleven earlier grids).
- Corrected the historical `1.0.2` changelog entries for the `||L_{xy}||_2` maximum grid and the deposited `1.0.2` DOI (`10.5281/zenodo.25739250`).
- Added exploratory failure grids `(12,4)` (indices `25,27`: `(2,4,4,2)`, mode `idx_0+4`: `(3,13,13,3)`) and `(10,5)` (indices `26,28`: `(1,5,5,1)`, mode `idx_0+4`: `(2,12,12,2)`) and exploratory perfect grids `(14,4)` (mode `idx_0+4`: `(4,10,10,4)`) and `(16,3)` (mode `idx_0+4`: `(3,9,9,3)`) to Table 2, Abstract, and Open Question, along with their measured/predicted gaps.
- Renamed Table 2 column header from `Perfect quartet (exploratory)` to `Quartet indices (exploratory counts)`.
- Added `evidence/explore_table2.py` to reproduce Table 2 counts, `||L_{xy}||_2` norms, and competitor gap predictions (separated from `evidence/verify.py`).
- Updated cover date to December 30, 2026, removed the trailing slash from `https://www.transoperability.com`, printed the `1.0.3` DOI (`10.5281/zenodo.25776106`) on page 1 and in `CITATION.cff`, and listed `1.0.2` (`10.5281/zenodo.25739250`), `1.0.1` (`10.5281/zenodo.25697997`), and `1.0.0` (`10.5281/zenodo.25510277`) under Previous versions.
- Retained `evidence/verify.py` and `witnesses/c12_even_quartet_1e8_witnesses.json` unchanged from `1.0.1` and `1.0.2`.

## 1.0.2 (December 29, 2026)
- Fixed `[GKR2023]` bibliographic page range from `1--28` to `135--150` (`doi:10.1515/advgeom-2022-0027`).
- Fixed the Neumann inertia bound in the Lemma from `||L_hat^{-1}||_2 <= 2||Y||_F/S` to `2||Y||_F/S^2` and clarified that the 13 lattice edge directions cover all cubical lower-star link comparisons.
- Tightened the quantitative Weyl band-separation bounds on the eleven tested grids to `||L_{xy}||_2 <= 82,000` (maximum `81,479` on `(10,4)`), with all `q=0` eigenvalues below `82,040` and all `q=1` eigenvalues above `6,732,000`.
- Updated the Table 1 caption to report the theorem formula evaluated at the actual grid mean `wbar_h`: `0.068350` for `m=4` and `0.068249` for `m=6`.
- Scoped the Abstract claims explicitly to the uniform-weight idealization and the tested grids, and noted the exploratory `(10,4)` exception.
- Added the uniform-weight competitor gap law `Delta approx min(wbar_v 4 sin^2(pi/k), wbar_h [4 sin^2(3 pi/m) - 4 sin^2(pi/m)])` (with only the `wbar_v` branch for `m=4`) to the Open Question, and added exploratory rows `(12,3)`, `(8,5)`, and `(10,4)` (indices `21,23` with counts `(1,4,4,1)`) to Table 2.
- Updated cover date to December 29, 2026, removed the trailing slash from `https://www.transoperability.com`, printed the `1.0.2` DOI (`10.5281/zenodo.25739250`) on page 1 and in `CITATION.cff`, and listed `1.0.1` (`10.5281/zenodo.25697997`) and `1.0.0` (`10.5281/zenodo.25510277`) under Previous versions.
- Retained `evidence/verify.py` and `witnesses/c12_even_quartet_1e8_witnesses.json` unchanged from `1.0.1`.

## 1.0.1 (December 28, 2026)
- Shortened title to 9 words (`Even-Width C24 Quartet Index Law on Half-Twisted Discrete Tori`) and removed the `texorpdfstring` remnant from PDF metadata `pdftitle`.
- Added the exact definition of the 3D cubical lower-star link Morse counts following Robins, Wood, and Sheppard (2011), unified naming across manuscript and verifier, contrasted with the full-span PL rule of Grunert, Kuehnel, and Rote (2023), and added a References section citing Davis and Kahan (1970), Forman (1998), Grunert, Kuehnel, and Rote (2023), and Robins, Wood, and Sheppard (2011).
- Narrowed the theorem claim to the uniform-weight idealization and first-order modulation; stated explicitly in the abstract that Morse perfection `(1,3,3,1)` is certified on `(4,3)`, `(4,4)`, and `(6,3)` and observed exploratorily on five larger even-width grids rather than proved for all even `m,k`.
- Added a quantitative Weyl band-separation paragraph showing disjoint `q=0` and `q=1` bands at `wz_base = 10^8`.
- Replaced the heuristic inertia acceptance rule in `evidence/verify.py` with the rigorous Neumann residual criterion (`4*rl_sq < S^4` and `16*y_sq^2*e_sq < (S^4*min_d)^2`), added a scale-invariant exact Davis-Kahan transfer check (`8*||r||_2^2 < gamma_0^2*dmin(v)^2`), Euler identity checks, index-shifted mutation negative controls, and `--negative` / unknown-argument CLI exit codes.
- Refined the 12 witnesses in `witnesses/c12_even_quartet_1e8_witnesses.json` from scale `10^12` (previous v1.0.0 SHA-256 `89430bfe41a254b6...`) to scale `10^24` (SHA-256 prefix `a107dd3a1bad8899`) so that exact Davis-Kahan eigenvector transfer passes on all 12/12 modes.
- Fixed the Rayleigh residual notation, added the inline definition of `E_y/E_x`, stated the exploratory reproduction procedure in Table 2, and added measured quartet-to-next-mode gaps (`20,030` to `30,136`) to the Open Question.
- Corrected the Concept DOI reference (`10.5281/zenodo.25510276`) and previous-version DOI (`10.5281/zenodo.25510277`), adopted the four-line author signature, A4 layout, `CITATION.cff`, and flat archive layout.

## 1.0.0 (December 22, 2026)
- Initial release (`10.5281/zenodo.25510277`).
