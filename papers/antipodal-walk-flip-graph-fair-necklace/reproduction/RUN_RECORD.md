# RUN RECORD — Version 1.0.1

- **Version:** `1.0.1`
- **DOI:** `doi:10.5281/zenodo.25651005`
- **Previous version:** `doi:10.5281/zenodo.25577844` (v1.0.0; concept: `doi:10.5281/zenodo.25577843`)
- **Environment:** Python 3.11.2; gcc (Debian 12.2.0-14+deb12u1) 12.2.0; pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)

## 1. Python Verifier (`scripts/verify_necklace_flip_walk.py`)
- `python3 -I -S -B -W error scripts/verify_necklace_flip_walk.py` -> exit `0`, empty stderr, `OVERALL: PASS (4/4 exact integer checks)`
- `python3 -O -I -S -B -W error scripts/verify_necklace_flip_walk.py` -> exit `0`, empty stderr, byte-identical stdout (SHA-256 `1df59958ba9e2bbb24067abddbedd02333fe6b5091dc5b1d66ac93b472d60afe`)
- `python3 -I -S -B -W error scripts/verify_necklace_flip_walk.py --negative` -> exit `2`, `NEGATIVE_CONTROL: PASS (4/4 corruptions caught across Checks 1-4; expected exit 2)`
- AST audit: `floats=0`, `banned_calls=0`, `asserts=0`, stdlib only

## 2. C99 Verifier (`scripts/verify_necklace_flip_walk.c`)
- `gcc -std=c99 -O3 -Wall -Wextra` vs `gcc -std=c99 -O1 -g -fsanitize=undefined -Wall -Wextra` -> byte-identical stdout (SHA-256 `96e3c449d82896119b78261de45a30be243132dc0d79030768c165362c51afa9`), exit `0`, `C99_K2_TOTAL: G3=5454/5454 G2_fail=5334/5454 PASS`, `C99_K3_TOTAL: G4=2430/2430 G3_fail=1183/2430 PASS`, `C99_N1_DOUBLE_GADGET: k=4 n=20 len=14 in G_5(N_1) PASS`
- `--negative` -> exit `2`

## 3. Typesetting & Visual Inspection
- 3-pass `pdflatex` on `main.tex` -> `necklace_flip_graph_antipodal_walk_1.0.1.pdf` (9 pages, A4, 424617 bytes, SHA-256 `bbe06d66584e810a606e47f3a56be081a32d981e4433b7e8c3dc90f5e81b15d9`, 0 warnings, 0 errors, 0 overfull boxes)
- Visual PNG inspection via `pdftoppm -png -r 150` verified Page 1 title/header block (single `December 2026`, previous & concept DOIs, both official URLs), Table 1 (Page 6), Table 2 & Section 6 Open Question (Pages 7–8), Changes from Version 1.0.0 (Pages 8–9), and Acknowledgments + References (Page 9).

## 4. Integrity
- `sha256sum -c SHA256SUMS.txt` -> all 8 tracked files `OK` (excluding `SHA256SUMS.txt` itself)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651005
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
