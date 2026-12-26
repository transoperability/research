# Run Record — Version 1.0.4

Date: 2026-12-24
Revision scope: Bibliography-only citation hygiene revision (split combined `Osborne2025` reference into `Osborne2025Note` and `Osborne2025Book` with the full published book title matching `doi:10.11647/OBP.0490`). No mathematical content, verification scripts, or Lean files changed from v1.0.3.

## Checks executed in this build

- `pdflatex -interaction=nonstopmode paper.tex` (2 passes): exit 0, 7 pages, A4.
- Verification scripts (`verify_uniform_4_5.py`, `verify_five_player_fm.py`, `verify_uniform_4_5.c`, `verify_five_player_fm.c`) and Lean 4 files (`lean/*.lean`) are bit-identical to v1.0.3.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25604894
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
