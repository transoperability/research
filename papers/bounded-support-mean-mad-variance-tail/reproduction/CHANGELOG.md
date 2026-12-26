# Changelog

## 1.0.6 (2026-12-26)
- Actually removed organization tokens (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `pdfkeywords` in `paper/main.tex` (now strictly `mean-MAD-variance, tail probability, unimodality, Khinchine representation, Cantelli inequality`).
- Actually replaced the single page-1 author URL with all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`).
- Actually removed the own-version DOI line (`10.5281/zenodo.25643833` and its non-clickable link macro) from page 1 of `paper/main.tex`, from `CITATION.cff`, and from `README.md`, retaining Concept DOI `10.5281/zenodo.25639364` and listing previous public versions `v1.0.5 (25643833)`, `v1.0.4 (25642005)`, and `v1.0.3 (25639365)`.
- Strengthened Corollary 1 (second case `d/(2 Delta)`): stated the variance-floor premise explicitly and upgraded the two displayed conditions to necessary and sufficient (`(Y - mu)_+ in {0, Delta}` a.s.).
- Corrected `Klaassen (2023)` to `Klaassen (2024)` in the `1.0.4` changelog entry.
- Verified every metadata and text claim above directly against the packaged diff prior to release.
- Verification logic (`verification/verify_release.py`) and figure assets are unchanged from v1.0.5.

## 1.0.5 (2026-12-26)
- Note (corrected in v1.0.6): the deposited v1.0.5 archive (`25643833`) still contained organization tokens in `pdfkeywords`, only `www.transoperability.com` on page 1, and an own-version DOI line (`25643833`) on page 1, `CITATION.cff`, and `README.md`; all three were actually fixed in v1.0.6.
- PDF metadata & header (reconciling v1.0.4 declarations with actual files): removed organization tokens from `pdfkeywords` in `paper/main.tex` (`mean-MAD-variance, tail probability, unimodality, Khinchine representation, Cantelli inequality`), added all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`) on page 1, bumped version to `1.0.5`, listed previous versions `v1.0.3 (10.5281/zenodo.25639365)` and `v1.0.4 (10.5281/zenodo.25642005)`, and removed the own-version DOI line and non-clickable link macro from page 1, `CITATION.cff`, and `README.md` (Concept DOI `10.5281/zenodo.25639364` retained).
- Bibliography: completed `Klaassen` reference title and publication details (`A Markovian Gauss inequality for asymmetric deviations from the mode of symmetric unimodal distributions`, Theory Probab. Math. Statist. 111, 9--19 (2024), `doi:10.1090/tpms/1215`, `arXiv:2312.06606`).
- Abstract clarity: added `(that is, Delta <= (1-mu)/2)` next to `mu < x <= (1+mu)/2` so the unimodal first-regime boundary is unambiguous in both `x` and `Delta`.
- Checksums: refreshed `SHA256SUMS` after rebuilding `paper/main.pdf`.

## 1.0.4 (2026-12-26, Zenodo 25642005)
- Added classical literature positioning and verified citations: Cantelli (1928), Khintchine (1938), Klaassen (2024), Roos et al. (2022), and De Schepper & Heijnen (1995).
- Clarified scope in title, abstract, and Corollary 1; added explicit Khinchine unimodality definition and `--negative` mutation control mode.

## 1.0.3 (2026-12-26, Zenodo 25639365)
- Theorem 1 corrected (`x - mu > d` and `x - mu <= d`); unimodal bound proof and exact equality condition added; earlier work credited; open question added.

## 1.0.2 (2026-12-26)
- Inlined rational witness table into `paper/main.tex`, moved generator script to `raw/generate_assets.py`, replaced verifier with standard-library exact `fractions.Fraction` verifier.
