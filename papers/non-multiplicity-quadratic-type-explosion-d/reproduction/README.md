# Non-Multiplicity Quadratic Type Explosion ($\liminf_{d\to\infty} T_{\max}^{\mathrm{non\text{-}mult}}(d)/d^2 \ge 1/8$), Super-Linear Excess for All $d \ge 18$, and All-$K$ Height-$(0,1,2)$ Lifting

- **Author**: Henry Chan Jung (ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))
- **Affiliation**: B2AGI / TRANSOPERABILITY (`https://transoperability.com`, `https://transoperability.org`)
- **Version**: 1.0.3 (December 2026)
- **Concept DOI**: `10.5281/zenodo.25467411`
- **Previous Version**: `10.5281/zenodo.25547662` (v1.0.2)

## Overview

This reproduction package contains the LaTeX source, compiled PDF manuscript, vector/raster figure assets, exact rational verification script, and cryptographic manifest for *Non-Multiplicity Quadratic Type Explosion ($\liminf_{d\to\infty} T_{\max}^{\mathrm{non\text{-}mult}}(d)/d^2 \ge 1/8$), Super-Linear Excess for All $d \ge 18$, and All-$K$ Height-$(0,1,2)$ Lifting* (Version 1.0.3).

## Contents

- `nonmultquad_1.0.3.pdf` — Compiled manuscript (10 pages, A4, `pdflatex`).
- `main.tex` — Self-contained LaTeX source for the manuscript.
- `fig_nonmultquad.pdf` / `fig_nonmultquad.png` — Figure 1 vector PDF and raster PNG (unchanged from v1.0.2).
- `verify_nonmultquad.py` — Standalone zero-floating-point exact rational (`fractions.Fraction`) verifier (unchanged from v1.0.2).
- `RUN_RECORD.txt` — Reproducible build, PDF metadata, and verification log.
- `CITATION.cff` — Machine-readable citation metadata referencing concept DOI `10.5281/zenodo.25467411`.
- `CHANGELOG.md` — Summary of revisions from Version 1.0.2 to Version 1.0.3.
- `SHA256SUMS.txt` — SHA-256 integrity manifest covering all 9 package files.

## Reproduction and Verification

Verify file integrity from inside `nonmultquad_1.0.3/`:

```bash
sha256sum -c SHA256SUMS.txt
```

Run the exact rational verifier in dual deterministic mode (standard and `-O` optimized; both produce byte-identical JSON stdout and exit 0):

```bash
python3 -I -S -B -W error verify_nonmultquad.py
python3 -O -I -S -B -W error verify_nonmultquad.py
```

Run the extended sweep (`--full`, 31 semigroups, exit 0) and negative-control trap suite (`--negative`, 4/4 traps caught, expected exit 2):

```bash
python3 -I -S -B -W error verify_nonmultquad.py --full
python3 -I -S -B -W error verify_nonmultquad.py --negative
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

- Manuscript (`nonmultquad_1.0.3.pdf`, `main.tex`, figures, documentation): CC BY 4.0.
- Verification script (`verify_nonmultquad.py`): MIT License.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648187
