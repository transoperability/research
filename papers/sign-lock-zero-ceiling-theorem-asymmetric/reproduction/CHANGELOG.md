# Changelog

## 1.0.4 (2026-12-26)
- Actually removed organization tokens (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `paper.tex` `pdfkeywords` (now strictly `moment problem, skewness, mean absolute deviation, third central moment, Jensen inequality, duality, sign lock`).
- Actually replaced the single page-1 author URL with all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`).
- Actually removed the own-version DOI line (`10.5281/zenodo.25643088`, which used a non-clickable link macro in `paper.tex`) from page 1 of `paper.tex`, from `CITATION.cff`, and from `README.md`, retaining Concept DOI `10.5281/zenodo.25512996` and adding `v1.0.3` (`25643088`) to the previous public versions list.
- Added the explicit truncated-grid disclosure in Section 3 noting that `R^2 d / (2R - d)` lies below `d/2` except on collapsed slices, so reported counts describe the truncated benchmark grid rather than the full trapezoid.
- Added the quantitative negative ceiling sentence `E[Y^{2k+1}] <= (d/2)(R^{2k} - d^{2k})` after Corollary 2, noted mutual exclusivity of the `v_min` branches in Section 1, and noted in the `H66` reference that no DOI was assigned in internal search.
- Verified every metadata and text claim above directly against the packaged diff prior to release.
- Verification logic (`verify_asym_floor_dual.py`) and figure assets are unchanged from v1.0.3.

## 1.0.3 (2026-12-26)
- Note (corrected in v1.0.4): the deposited v1.0.3 archive (`25643088`) still contained organization tokens in `pdfkeywords`, only `www.transoperability.com` on page 1, and an own-version DOI line (`25643088`) on page 1, `CITATION.cff`, and `README.md`; all three were actually fixed in v1.0.4.
- Cleaned `paper.tex` `pdfkeywords` to strictly topical terms (removing organization tokens) and listed all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`) on page 1 and in `README.md`.
- Removed the own-version DOI line (`25641404`, which used a non-clickable link macro) from page 1 of `paper.tex`, `CITATION.cff`, and `README.md`.
- Reconciled previous version lineage across `paper.tex`, `CITATION.cff`, and `README.md` (`v1.0.2` `25641404`, `v1.0.1` `25638253`, `v1.0.0` `25512997`) and corrected the `README.md` PDF filename/page count to `paper.pdf` (3-page A4 manuscript).
- Moved the `1.0.2` entry below `# Changelog` and noted factually what remained in the deposited v1.0.2 archive.
- Verification logic (`verify_asym_floor_dual.py`) and figure assets are unchanged from v1.0.2.

## 1.0.2 (2026-12-26)
- Completed Smołalski (2020) bibliography title and added `doi:10.1016/j.measurement.2019.106968` (H66 DOI not assigned in internal search).
- Note (corrected in v1.0.3): the deposited v1.0.2 archive still contained organization tokens in `pdfkeywords`, only `www.transoperability.com` on page 1, and an own-version DOI line (`25641404`); those were cleaned in v1.0.3. updated Version to `1.0.2` and listed previous published versions `v1.0.0` (`25512997`) and `v1.0.1` (`25638253`).
- Clarified the uniform threshold sharpness scope in Corollary 2 (`R <= L` non-empty regime).
- Added the exact identity `C(L,d) = U_kc(L,d,v_min)` and decreasing monotonicity of `U_kc` on `d > R` to Open Question 1.
- Marked the abstract's `49.6797%` figure explicitly as an exact rational lower bound.


## 1.0.1 (2026-12-26)
- De-duplicated the benchmark grid from 1,230 raw entries to 1,150 distinct points (two collapsed slices at `L = 3/5`, `d/(2LR) = 5/6` and `11/12` accounted for 80 duplicate entries). Updated Abstract, Section 3, Table 1, Figure 1(b), `raw/make_fig1.py`, and `verify_asym_floor_dual.py`.
- Separated strict three-way wins (`434 -> 484`) from ties at zero (`23` at `v = d^2`), highlighting the plurality reversal from `W_kc` (`521` vs. `457`) to `W_fl^sl` (`507` vs. `473`).
- Corrected the Figure 1(a) caption to state the exact plotted variance interval `[v_min, L^2 d / (2L - d)]` as a subset of `[v_min, d/2]`.
- Clarified that `1211783988749/2439192977500` (~49.68%) is the exact rational lower bound from the `10^-14` interval enclosure at `(2/5, 2/5, 321/2000)`.
- Added Corollary 2 proving the sign-lock threshold `R` extends to all odd central moments `E[Y^{2k+1}] <= 0` (`k >= 1`) with uniform sharpness, settling Open Question 2.
- Added feasibility remark (`R <= 1/2` for equality witness; empty sign-lock region for `R > 1/2`) and noted the variance-free negative ceiling formula in Open Question 1 (`d <= 2LR < 2R`).
- Connected all bibliography entries in the main text, corrected the `H73` citation to Version 1.0.1 (`doi:10.5281/zenodo.25442761`), added `H128` DOI (`doi:10.5281/zenodo.25512947`), and added external literature citations (`Smolalski 2020`, `Meer & Weeks 2024`).
- Updated metadata: removed duplicate author URL, added `b2agi.com` and `www.transoperability.org`, cleaned topical keywords, added `CC-BY-4.0` license to `CITATION.cff`, and standardized the AI-use section heading to `Use of AI tools.`.
- Updated `verify_asym_floor_dual.py` to check deduplicated counts, verify odd-moment Jensen chains (`k = 1, 2, 3`), label the dual-slack check as a 9-point sample per side, and exit with status `1` on unknown CLI arguments.

## 1.0.0 (2026-12-22)
- Initial release (`doi:10.5281/zenodo.25512997`).
