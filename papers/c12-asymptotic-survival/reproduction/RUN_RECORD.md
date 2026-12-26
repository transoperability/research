# Run Record

- Package: `c12-asymptotic-survival-1.0.1`
- Coupling: `wz_base = 100000000` (scale `10^20`)
- Concept DOI: `10.5281/zenodo.25614116` (previous version 1.0.0: `10.5281/zenodo.25614117`)
- Unchanged verifier & witnesses (byte-identical to v1.0.0):
  - `evidence/verify.py`: SHA-256 `060b8c638b06afaca507833c63069f86b4673cc7079adbb7238d87b4691f272b`
  - `witnesses/c12_asymptotic_wz1e8_witnesses.json`: SHA-256 `d81521d497def8be922b95ecd38122208b5607ca7aad5a039ffbc11e2267d5fb` (27 witnesses)
- Prior v1.0.0 dual-mode verification (unchanged files): `python3 -I -S -B -W error evidence/verify.py` and `-O`
  - `RC1=0 RC2=0 ERR1=0 ERR2=0 DIFF=0`
  - `AST_SELF_AUDIT=PASS viols=[]`
  - `PROFILES {'untwisted': [4, 4, 4], 'half_twist': [4, 2, 2], 'point_inv': [2, 2, 3]}`
  - `TOTALS untwisted=12 half_twist=8 point_inv=7`
  - `NEGATIVE_CONTROLS=PASS dmin_const=0 dmin_sep=0`
  - `ORDER_CHECK=PASS`
  - `OVERALL=PASS`
- Version 1.0.1 verification note: `evidence/verify.py` and `witnesses/c12_asymptotic_wz1e8_witnesses.json` were not modified and were not re-executed in this delta typesetting run; `wh`/`wv` ranges (`[9985, 10071]`, `[10000, 10094]`) and twisted-seam eigenvalue brackets were independently recomputed directly from the witness JSON.
- Typesetting: 3-pass `pdflatex`, `LOG_ISSUES_COUNT=0`, `Author: Henry Chan Jung`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25619097
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
