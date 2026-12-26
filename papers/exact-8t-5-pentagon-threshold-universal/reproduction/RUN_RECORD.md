# Reproducibility and Verification Record

- **Title**: The Exact 8t/5 Pentagon Threshold and Universal Odd-Cycle Hierarchy for Crossing Cuts Under Tree Packing
- **Version**: 1.0.1
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Date**: 2026-12-26

## Deterministic PDF Build
```bash
cd paper
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
```
Output: `paper/main.pdf` (3 pages, 0 warnings, 0 overfull/underfull boxes).

## Dual-Mode Exact Integer Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```
Both modes produce identical output:
```text
PENTAGON_THRESHOLD_PASS checks=297 fails=0 lifted_t_max=15 sep_cases=7 neg_ctrl=2
```

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25642218
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
