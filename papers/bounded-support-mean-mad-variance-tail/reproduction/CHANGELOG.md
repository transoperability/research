# Changelog

## 1.0.7 (2026-12-26)
- Record-integrity & metadata audit (with live grep output on the shipped files below):
  - `pdfinfo paper/main.pdf` Keywords: `mean-MAD-variance, tail probability, unimodality, Khinchine representation, Cantelli inequality` (`ORG_TOKEN_IN_PDFKEYWORDS=0`).
  - Page 1 header and `README.md`: list Concept DOI `10.5281/zenodo.25639364`, previous public versions `v1.0.6 (25645409)`, `v1.0.5 (25643833)`, `v1.0.4 (25642005)`, `v1.0.3 (25639365)`, and all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`). No own-version DOI line or `\nolinkurl` (`NOLINKURL_COUNT=0`, `CITATION_DOI_LINE=0`).
  - Zero `-rc` suffixes and zero internal leaks in shipped files or PDF text (`RC_IN_SHIPPED_TEXT=0`, `RC_IN_PDF_TEXT=0`, `LEAKS=0`, `LEAKS_PDF=0`).
- Added citation `Ion, Klaassen & van den Heuvel (2023)`, *TEST* 32(2), 566--601 (`doi:10.1007/s11749-022-00844-9`) in Introduction and References, distinguishing variance standardization from MAD standardization.
- Aligned Abstract and Corollary 1 title/proof with the exact necessary-and-sufficient characterization of the `d/(2 Delta)` regime on `[0,1]`; moved necessity justification from Corollary 1 statement into the proof and stated the conditioning event `(Y < mu)`.
- Added the exact variance-attainment interval `[4d/(15(2-5d)), 3d/10]` (`d <= 2/9`, meeting at `sigma^2 = 1/15` for `d = 2/9`) for the test slice `mu = m_0 = 1/2`, `x = 7/10` to `Open questions` (four-part `Settled / Open / Decisive step / Start here` format).
- Clarified Figure 1 caption parameter provenance (W1 in panel (a), W3 in panel (b)) and tightened Acknowledgements.
- Adjusted geometry margin to `16.5mm`, inline display of the open-question interval, and `\raggedright` bibliography to keep the compiled PDF at 4 balanced A4 pages.
- Verification script (`verification/verify_release.py`) unchanged from v1.0.6 (`--mode=self` and `-O --mode=paper` both exit 0, stderr 0 B, stdout SHA-256 `a3ea10e991b1831b010885f987d8eed6224c59764a6252a8e398a09cbd1cd28e`; `--negative` exit 1; `--bogus` exit 2).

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
