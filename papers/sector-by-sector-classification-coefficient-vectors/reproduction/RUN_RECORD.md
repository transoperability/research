# Run Record — Version 1.0.2

Date: 2026-12-24
Revision scope: Post-release review revision correcting the Abstract phrasing on injectivity of `R(a,b)` to match Corollary 1(2). All verification scripts and the Lean 4 file are bit-identical to v1.0.1.

## Checks executed in this build

- `pdflatex -interaction=nonstopmode hvbm-polarized-gluon-sectors.tex` (2 passes): exit 0, 5 pages, A4.
- `check_independent_hvbm_gluon.py`, `verify_hvbm_gluon_release.py`, and `HVBMGluonMixing.lean`: bit-identical to v1.0.1.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25610892
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
