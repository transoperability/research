# RUN RECORD — Version 1.0.5 (post-release review revision)

- **Version:** `1.0.5`
- **Previous version:** `doi:10.5281/zenodo.25572390` (v1.0.4; concept: `doi:10.5281/zenodo.25467531`)
- **Environment:** Python 3.11.2; pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)

## 1. Verifier Checks (`scripts/verify_split_stratum_cut_cone.py`)
- `python3 -I -S -B -W error scripts/verify_split_stratum_cut_cone.py` -> exit `0`, empty stderr, `OVERALL: PASS (4/4 exact pure-Fraction checks)`
- `python3 -O -I -S -B -W error scripts/verify_split_stratum_cut_cone.py` -> exit `0`, empty stderr, byte-identical stdout (SHA-256 `1dd3f4c8252c2338ee1cacd2750acf9ed847dbe3dad828c00e0c5a72897bbd54`)
- `python3 -I -S -B -W error scripts/verify_split_stratum_cut_cone.py --negative` -> exit `2`, `NEGATIVE_CONTROL: PASS (4/4 corruptions caught across Checks 1-4; expected exit 2)`
- AST audit: `floats=0`, `float_calls=0`, `asserts=0`, stdlib only

## 2. Typesetting & Visual Inspection
- 3-pass `pdflatex` on `main.tex` -> `split_stratum_cut_cone_1.0.5.pdf` (11 pages, A4, 498470 bytes, 0 warnings, 0 errors, 0 overfull boxes)
- Visual PNG inspection via `pdftoppm -png -r 140` verified Page 1 title/header block (single `December 2026`, both official URLs `.com` and `.org`, concept DOI `25467531`), Corollary 3 ($n = 3$ and $n = 4$ closure, Page 8), Changes from Version 1.0.4 (Page 10), and References [1]–[9] including the sister flat-stratum paper (Page 11).

## 3. Integrity
- `sha256sum -c SHA256SUMS.txt` -> all 6 tracked files `OK` (excluding `SHA256SUMS.txt` itself)

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25649224
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
