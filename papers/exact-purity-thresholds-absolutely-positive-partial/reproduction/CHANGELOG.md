# Changelog

## 1.0.0-rc1 (2026-12-17)
- Initial four-part flagship integration covering exact thresholds `n_0(3)=9, n_0(4)=14, n_0(5)=19, n_0(6)=23, n_0(7)=27, n_0(8)=31, n_0(9)=35, n_0(10)=41`, quadratic regimes `11 <= m <= 24` (`floor((m^2+5m+9)/4)+1`) and `m >= 25` (`floor((m^2+5m+7)/4)+1`), sound Abel telescoping repair (`m >= 54`, `m_0=29`), and PP13/PP14 certificate compression appendix (`9,741 -> 5,881 -> 2,157` leaves).
- Pure standard-library exact rational verifier `verification/verify.py` with 5 negative controls.
- Transparently records prior numerator corrections at `(5,18)` and `(6,21)` and the external-attribution note for the `10 x 40` Sturm re-verification.

## 1.0.0-rc2 (2026-12-17) — Polish Only
- Added PDF metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`) via `\hypersetup`.
- Enabled `T1`/`utf8`/`lmodern` encoding and updated the external-attribution note wording on p. 3 (§4) to eliminate backtick/combining-accent extraction artifact.
- Updated References [4] and [5] with verified author name `A.~T.~Tran` (Anh T. Tran) and exact arXiv titles for `arXiv:2611.01306v1` and `arXiv:2611.01492v1`.
- No mathematical statements, proofs, tables, data, or verifier files changed.

## 1.0.1 (2026-12-17) — Attribution and Primary-Source Correction
- Corrected reference `[1]` (`arXiv:2608.03390v2`) authors to J. Ahiable, N. B. T. Kothakonda, and A. Winter and title to *The geometry of absolute separability and other convex matrix properties from spectrum* (dropped unverified page number).
- Replaced `Section 6, Open Problem 2` with the unnumbered eventual-threshold question in `Section 8 (p. 33)` of Tran (2026, `arXiv:2611.01492v1`), explicitly crediting Theorem A, Theorem B (refuting both branches for $m \ge 10$ at $4m-2$ and $4m$), and Proposition 4.3.
- Rewrote the abstract opening per post-release review; added open question on Proposition 4.3 at $(10,40)$.
- Removed internal intake identifiers from `README.md`, `RUN_RECORD.md`, `CITATION.cff`, `verification/verify.py`, and `witnesses/thresholds.json`.
- Mathematics unchanged.

## 1.0.2 (2026-12-18) — Attribution Wording & Citation Distinction
- Replaced the internal team name on p. 3 (§4) and in the changelog lines above with the neutral `external-attribution note` wording while preserving the statement that the original letter is unconfirmed and the mathematical result stands on the verified primary replay.
- Added a footnote in Table 1 distinguishing Tran (2026, `arXiv:2611.01306v1`, provides `m = 3` results) from Tran (2026, `arXiv:2611.01492v1`, poses the threshold question).
- Updated `Previous version` to `10.5281/zenodo.25336256`.
- Mathematics, `verification/verify.py`, and `witnesses/thresholds.json` unchanged.

## 1.0.2 (2026-12-18) — Hildebrand Citation Correction
- Fixed Hildebrand (2007) citation journal/volume/article from `J. Math. Phys. 48, 102108` to `Phys. Rev. A 76, 052325` in both Table 1 (first row) and References `[2]` (p. 7), per Crossref DOI `10.1103/physreva.76.052325`.
- Bumped version from `1.0.2` to `1.0.2`. Mathematics, `verification/verify.py`, and `witnesses/thresholds.json` are byte-identical to `1.0.2`.
