# Run Record — Version 1.0.4

- **Manuscript:** *Sharp Half-Sum Height Obstructions, Quadratic-Profile Collisions, and Complementary-Involution Bounds on the Lorentz Cut-Cone Boundary*
- **Author:** Henry Chan Jung (`ORCID 0009-0007-6512-3326`)
- **Version:** `1.0.4` (`December 2026`, `doi:10.5281/zenodo.25573078`)
- **Previous Version:** `doi:10.5281/zenodo.25561255` (v1.0.3; concept DOI `doi:10.5281/zenodo.25467128`)

## 1. Exact Rational Verifier Audit

`verify_half_sum_sharp.py` is unchanged from Version 1.0.3 (`SHA-256`: `d50ce2d50c35b419745eb9e4d6eab70bfefaa161ec8234857e162d4cc3d063b0`; stdlib `fractions.Fraction` and `sys` only; AST check: `0` float literals, `0` `float()` calls, `0` `assert` statements).

- **Normal run:** `python3 -I -S -B -W error verify_half_sum_sharp.py` -> exit `0`, empty `stderr`
- **Optimized run:** `python3 -O -I -S -B -W error verify_half_sum_sharp.py` -> exit `0`, empty `stderr`
- **Byte-identical stdout SHA-256:** `a275998ed8dfd69a66ffd33712f66bc4734a6aa00e1b8c4a52ece93308ed1cbf`
- **Summary line:** `TOTAL_CERTIFICATES: 1300` (`50 + 50 + 108 + 366 + 726`), `ALL_SUITES_PASS`
- **Negative control:** `python3 -I -S -B -W error verify_half_sum_sharp.py --negative` -> exit `2` (`NEGATIVE_CONTROL_EXPECTED_FAIL: quadratic-profile collision rank<4 confirmed (exit 2)`)

## 2. Manuscript Build Record

- **Compiler:** `pdfTeX 1.40.24`, 3 consecutive passes (`pdflatex -interaction=nonstopmode -halt-on-error main.tex`)
- **Log hygiene:** `0` errors, `0` warnings, `0` overfull/underfull boxes
- **Output PDF:** `half_sum_sharp_1.0.4.pdf`
  - Pages: `10` (A4, `595.276 x 841.89 pts`)
  - Size: `500,233` bytes
  - SHA-256: `2bb329cfcf6ac273329e73f43788a1f600f66e67bd6ff3863653d06ebbc195a7`
- **LaTeX Source:** `main.tex`
  - Size: `45,153` bytes
  - SHA-256: `ab69acebca9adb2ab5cf1751b0b5677bd4467e16e201667402fea0cdf421e2c4`
- **Vector Figure:** `fig_half_sum_sharp.pdf` (unchanged from v1.0.3)
  - Size: `44,448` bytes
  - SHA-256: `88291f1a6a465309092f4b4bc0962c7dd9b0b8706ef5e3a23c7062f41e3f0678`

## 3. Manifest Check

```bash
sha256sum -c SHA256SUMS.txt
```

All 8 tracked files pass `sha256sum -c SHA256SUMS.txt` after fresh archive extraction.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25573078
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
