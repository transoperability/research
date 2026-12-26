## 1.0.5 (2026-12-21)
- Post-release review revision (patch; mathematics, Theorem 1, Lemma 2, Table 2, §§3–6, and all 8 Python verification scripts unchanged vs 1.0.4):
  - Section 1, first paragraph: replaced the overbroad opening phrase ("isolate the exact parity obstruction a class would have to avoid to need more than three") with the exact statement matching Lemma 2 (`TS_min >= 6` forces the impossible trace `{001,010,100,111}`) and explicitly noted that whether an analogous obstruction governs the passage from 3 to 5 is left open (Section 6).
  - Updated version header to `Version 1.0.5, 21 December 2026` (previous version `10.5281/zenodo.25376913`, v1.0.4) and `CITATION.cff` to `version: 1.0.5` / `date-released: 2026-12-21`.
  - Recompiled `paper/main.pdf` via 3-pass `pdflatex` (pdfTeX-1.40.24, 8 pp., 273,209 bytes, SHA-256 `c7700962837011bfe91c9d3af71f1d1aed1b66669a9d15498db52eefb65bf72c`).

## 1.0.4 (2026-12-18)
- Editorial art pass for the original authors (mathematics and all 8 Python verification scripts unchanged vs 1.0.3):
  - Refined Section 1 opening around the VC-dimension-1 vs Warmuth ten-concept puzzle, the [3,6] baseline, and the universal bound 5.
  - Highlighted the decisive one-sentence mechanism of Lemma 2 before the parity-collapse proof (Section 4).
  - Sharpened Frontier B05 in Section 6 (where to start tomorrow: three-side colouring analogue vs search at n>=12, |C|>=44).
  - Expanded keywords to 9 in both `pdfkeywords` and visible `Keywords:` line (`B2AGI, Transoperability, Theory of Transoperability, ToT` added).
  - Standardized `Use of AI tools.` paragraph to the fixed house sentence.
  - Recompiled `paper/main.pdf` via 3-pass `pdflatex` (pdfTeX-1.40.24, 8 pp., 273,098 bytes, SHA-256 `01abc818ff5ed1337e2897e1b04b1c74d0adab74b6d25378ba91b83e23805c61`).

# Changelog

## 1.0.3 (2026-12-18)
- Previous version: 10.5281/zenodo.25340501 (v1.0.2; earlier: 10.5281/zenodo.25325909, v1.0.0).
- Rebuilt PDF with 3-pass `pdflatex` and recorded `Producer`, `CreationDate`, `Pages`, and `paper/main.pdf` SHA-256 directly from the built PDF via `pdfinfo` in `RUN_RECORD.txt` and `README.md`.
- Removed any historical `SOURCE_DATE_EPOCH=1700000000` build-timestamp claim (actual v1.0.0 PDF creation time was `2026-12-17 11:39:10 UTC`).
- Softened the introductory sentence citing `arXiv:2612.20212`, `arXiv:2612.21318`, and `arXiv:2612.23478` to "claimed in recent preprints ... primary texts not independently verified here".
- Added this `CHANGELOG.md` and normalized the archive root directory to `rtd-vc2-le5-1.0.3/`.
- Mathematics and all 8 Python verification scripts are byte-identical to v1.0.2.

## 1.0.2 (2026-12-17, Zenodo 25340501)
- Strengthened Corollary 1 from "three coordinates" to "at most four coordinates".
- Corrected DFSZ citation year from 2015 to 2014.
- Added reference sentence noting the December 2026 arXiv preprints on large VC dimension.
- Refined Lemma 2 naming and statement, and added `verification/verify_rtd_vc2_complement.py` (254/254 subclasses of `{0,1}^3` with `VCD <= 2`, including `|C|=7`, plus set-level parity collapse check).

## 1.0.0 (2026-12-17, Zenodo 25325909)
- Initial public release.
- Attribution & scope (2026-12-18): distinguished the conditional 5m+4 fiber-exchange argument and n<=4 special-case proof from the prior arbitrary-domain (3,6) bound of Kudriashov (2026, Athanor lab, online preprint v1, 10 Nov 2026) across Abstract, Table 1, Corollary 1, Acknowledgements, and References.
- Preprint references (2026-12-18): replaced bare December 2026 arXiv IDs in Section 1 with author/date/theorem attributions and added bibliography entries for arXiv:2612.20212, arXiv:2612.21318, and arXiv:2612.23478.
