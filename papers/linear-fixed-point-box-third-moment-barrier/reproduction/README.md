# The Box-Constrained Quadratic-Shift Third-Moment Barrier, Exact Fano Sharpness, and Analytic Exclusion of $[14,7,\ge 3]$ from Binary Linear Fixed-Point Codes

- **Author**: Henry Chan Jung (ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))
- **Affiliation**: B2AGI / TRANSOPERABILITY (`https://transoperability.com`, `https://transoperability.org`)
- **Version**: 1.0.2 (December 2026)
- **Concept DOI**: `10.5281/zenodo.25314022`
- **Previous Version**: `10.5281/zenodo.25547970` (v1.0.1)

## Overview

This reproduction package contains the LaTeX source, compiled PDF manuscript, exact rational verification script, and cryptographic manifest for *The Box-Constrained Quadratic-Shift Third-Moment Barrier, Exact Fano Sharpness, and Analytic Exclusion of $[14,7,\ge 3]$ from Binary Linear Fixed-Point Codes* (Version 1.0.2).

The paper proves the sharp box-constrained third-moment lower bound for binary linear fixed-point codes (Theorem 1), establishes exact sharpness on the $[7,4,3]$ Hamming code and its Fano plane geometry (Theorem 2), derives the exact closed-form cubic excess and analytic exclusion of $[14,7,\ge 3]$ without computer search (Theorem 3), and characterizes the boundary $n \ge 2^{r-1}+w-1$ (Section 2) and structural open questions (Section 5).

## Contents

- `box_third_moment_1.0.2.pdf` — Compiled manuscript (7 pages, A4, `pdflatex`).
- `main.tex` — Self-contained LaTeX source for the manuscript.
- `verify_box_third_moment.py` — Independent exact rational (`fractions.Fraction`) verifier for all algebraic identities, Fano sharpness, $[14,7,\ge 3]$ exclusion, and negative-control traps.
- `RUN_RECORD.txt` — Reproducible build and verification log (PDF metadata, dual-mode verifier hashes, negative-control results).
- `CITATION.cff` — Machine-readable citation metadata (referencing concept DOI `10.5281/zenodo.25314022`).
- `CHANGELOG.md` — Summary of revisions from Version 1.0.1 to Version 1.0.2.
- `SHA256SUMS.txt` — SHA-256 integrity manifest covering all 7 package files.

## Reproduction and Verification

Verify file integrity from inside `box_third_moment_1.0.2/`:

```bash
sha256sum -c SHA256SUMS.txt
```

Run the exact rational verifier in dual deterministic mode (standard and `-O` optimized; both produce byte-identical stdout and exit 0):

```bash
python3 -I -S -B -W error verify_box_third_moment.py
python3 -O -I -S -B -W error verify_box_third_moment.py
```

Run the negative-control trap suite (expected exit code 2, `NEGATIVE_TRAPS_DETECTED: 3/3`):

```bash
python3 -I -S -B -W error verify_box_third_moment.py --negative
```

Rebuild the manuscript from source:

```bash
pdflatex main.tex
pdflatex main.tex
pdflatex main.tex
```

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## License

- Manuscript (`box_third_moment_1.0.2.pdf`, `main.tex`, documentation): CC BY 4.0.
- Verification script (`verify_box_third_moment.py`): MIT License.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648375
