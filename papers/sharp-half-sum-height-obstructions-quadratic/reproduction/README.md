# Sharp Half-Sum Height Obstructions, Quadratic-Profile Collisions, and Complementary-Involution Bounds on the Lorentz Cut-Cone Boundary (Version 1.0.4)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Official URLs:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.4` (`December 2026`, `doi:10.5281/zenodo.25573078`)
- **Previous Version:** `doi:10.5281/zenodo.25561255` (v1.0.3; concept DOI: `doi:10.5281/zenodo.25467128`)

## Bundle Contents

All 8 tracked files in `half_sum_sharp_1.0.4/` are listed in `SHA256SUMS.txt` (which excludes itself):

| File | Role | Size (bytes) |
| --- | --- | ---: |
| `half_sum_sharp_1.0.4.pdf` | Compiled 10-page A4 manuscript | 500,233 |
| `main.tex` | LaTeX source (`pdflatex`, 0 warnings) | 45,153 |
| `fig_half_sum_sharp.pdf` | Vector Figure 1 (unchanged from v1.0.3) | 44,448 |
| `verify_half_sum_sharp.py` | Pure-rational stdlib verifier (1,300 certificates; unchanged from v1.0.3) | 18,430 |
| `README.md` | Package overview and reproduction instructions | — |
| `RUN_RECORD.md` | Exact verification and build record | — |
| `CHANGELOG.md` | Revision history through Version 1.0.4 | — |
| `CITATION.cff` | Machine-readable citation metadata (concept DOI `10.5281/zenodo.25467128`) | — |
| `SHA256SUMS.txt` | SHA-256 manifest for the 8 tracked bundle files | — |

## Verification & Reproduction

Run from inside the unpacked `half_sum_sharp_1.0.4/` directory:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_half_sum_sharp.py > run_normal.txt
python3 -O -I -S -B -W error verify_half_sum_sharp.py > run_opt.txt
cmp run_normal.txt run_opt.txt
python3 -I -S -B -W error verify_half_sum_sharp.py --negative
```

Expected outcomes:
- `sha256sum -c SHA256SUMS.txt` reports `OK` for all 8 tracked files.
- Normal and `-O` verifier runs exit `0` with empty `stderr` and byte-identical `stdout` (SHA-256 `a275998ed8dfd69a66ffd33712f66bc4734a6aa00e1b8c4a52ece93308ed1cbf`, `TOTAL_CERTIFICATES: 1300`, `ALL_SUITES_PASS`).
- `--negative` exits with code `2` (`NEGATIVE_CONTROL_EXPECTED_FAIL: quadratic-profile collision rank<4 confirmed (exit 2)`).

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25573078
