# Changelog

## 1.0.5 — 2026-12-26
- Actually removed organization tokens (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `paper.tex` `pdfkeywords` (now strictly `moment problem, skewness, MAD, duality, floor collapse`).
- Actually replaced the single page-1 author URL with all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`).
- Actually removed the own-version DOI line (`10.5281/zenodo.25642785`, which used a non-clickable link macro in `paper.tex`) from page 1 of `paper.tex`, from `CITATION.cff`, and from `README.md`, retaining Concept DOI `10.5281/zenodo.25512946` and listing previous public versions v1.0.4 (`25642785`), v1.0.3 (`25641437`), v1.0.2 (`25639510`), and v1.0.1 (`25636675`).
- Removed the raw superscript token from `pdfsubject` to eliminate a `hyperref` PDF-string warning.
- Verified every metadata claim above directly against the packaged diff prior to release.
- Verification logic (`verify_floor_dual_envelope.py`) and figure assets are unchanged from v1.0.4.

## 1.0.4 — 2026-12-26
- Note (corrected in v1.0.5): the deposited v1.0.4 archive (`25642785`) still contained organization tokens in `pdfkeywords`, only one author URL (`www.transoperability.com`) on page 1, and an own-version DOI line (`25642785`) on page 1, `CITATION.cff`, and `README.md`. All three were actually fixed in v1.0.5.
- Removed organization tokens from `paper.tex` `pdfkeywords` (now strictly `moment problem, skewness, MAD, duality, floor collapse`).
- Removed the own-version DOI line (`25641437`, which used a non-clickable link macro) from page 1 of `paper.tex`, `CITATION.cff`, and `README.md`; listed Concept DOI `10.5281/zenodo.25512946` and previous public versions v1.0.3 (`25641437`), v1.0.2 (`25639510`), and v1.0.1 (`25636675`).
- Listed all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`) on page 1 and in `README.md`, and aligned the AI disclosure heading to `Use of AI tools.`.
- Verification logic (`verify_floor_dual_envelope.py`) and figure assets are unchanged from v1.0.3.

## 1.0.3 — 2026-12-26
- Note (corrected in v1.0.4): the deposited v1.0.3 archive still contained organization tokens in `pdfkeywords`, only one author URL, and an own-version DOI line (`25641437`) on page 1, `CITATION.cff`, and `README.md`; those were actually cleaned in v1.0.4. Removed stale `SELF-24961794-H128_v1.0.2.pdf` from the package.
- Added check 13 (`tight_dual_slack_all_289`) in `verify_floor_dual_envelope.py`, certifying the tight-mode dual slack certificate (`lambda = d^4 / delta`) across all 289 distinct (369 raw) eligible points where `d >= R` or `d >= L`.
- Defined `mu_3^max(L,d,v) = sup E[Y^3]` and `mu_3^min(L,d,v) = inf E[Y^3]` explicitly in Section 1.
- Completed Smołalski (2020) full title (*Identifying the asymmetry of finite support probability distributions on the basis of the first two moments*) and verified DOI `doi:10.1016/j.measurement.2019.106968`.

## 1.0.2 — 2026-12-26
- Added the explicit feasibility sentence in Remark 1(i): as `v -> d^{2+}`, `a + b = 2v/d -> 2d` and `ab = v -> d^2`, so `a, b -> d < min(L, R)` and `{-a, b} subset [-L, R]` for sufficiently small `v - d^2 > 0`.
- Reconciled `CHANGELOG.md` and `paper.tex` metadata: confirmed `pdfkeywords` contains only topical terms (no organization tokens) and no self-version DOI line is printed on page 1, `CITATION.cff`, or `README.md` (retaining Concept DOI `10.5281/zenodo.25512946` and previous public version v1.0.1 `10.5281/zenodo.25636675`). Note: the archived Zenodo v1.0.1 tarball differed from the local clean `paper.tex`.
- Closed Open Question 1 by implementing the exact asymmetric tightening (`U_fl^tight = 2d^2 sqrt(v - d^2)` for `d >= R` or `d >= L`) in `verify_floor_dual_envelope.py` (check 12): `289` distinct points (`369` raw) tightened, shifting distinct three-way winners to `W_fl^tight 446 / W_cs 170 / W_kc 511 / tie 23` (raw: `486 / 170 / 511 / 63`; `T_AMBIG=0`). Added the note that for `L != R`, `d <= 2LR < max(L, R)` so at most one side is tightened (and at `L=R=1/2`, `d=1/2` gives `v=d^2=1/4` where the bound already vanishes).
- Narrowed the remaining Open Question to reducing the quadratic coefficient `(1 + 4d)` via a free linear term `alpha(|y| - d)`, since `4d^2` is already optimal by Remark 1(i).
- Defined "eligible" benchmark pairs (`d <= min(L, R)`) in the Abstract, noted the upper cap `v_{2pt}^R` in Section 3, and listed distinct winner counts beside raw counts in the Fig. 1(b) caption.

## 1.0.1 — 2026-12-26
- Narrowed the Discussion comparison claim from "the best previously known closed-form cap" to the two caps `min(W_kc, W_cs)` of H73, citing companion mean-MAD-variance records and classical bounded-support skewness bounds (Smolalski 2020; Meer and Weeks 2024).
- Corrected the H73 bibliography entry from version 1.0.0 (`25424785`) to version 1.0.1 (`doi:10.5281/zenodo.25442761`), which introduces the Cauchy-Schwarz cap.
- Reported both de-duplicated (`1,150` distinct points; `80` duplicates from collapsed slices at `L=3/5, r=5/6` and `11/12`) and raw (`1,230`) grid statistics, separating strict `W_fl` wins (`434` distinct / `474` raw) from exact `v=d^2` ties (`23` distinct / `63` raw).
- Added Remark 1 on asymptotic floor sharpness of `4d^2 sqrt(v-d^2)` (`d < min(L,R)`) and asymmetric tightening `U_fl^tight = 2d^2 sqrt(v-d^2)` for `d >= R`, moving the derivation to Settled.
- Clarified the mirror-bound convention in Corollary 1, noted `0.0075001` rounding in Fig. 1, and stated `v_min(L,d) = d^2 iff d <= min(L,R)` in the abstract.
- Cleaned page-1 author links (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`, removed duplicate line), removed organization tokens from keywords, removed the self-version DOI line per house rule (retaining Concept DOI `25512946` and previous version DOI `25512947`), and added `license: CC-BY-4.0` to `CITATION.cff`.
- Updated `verify_floor_dual_envelope.py` to emit de-duplicated and tie-at-0 counters and reject unknown CLI arguments with exit code 1.

## 1.0.0 — 2026-12-22
- Initial release proving `W_fl(d, v) = (1 + 4d)(v - d^2) + 4d^2 sqrt(v - d^2)` and exact rational interval checks across the 1,230-entry grid.
