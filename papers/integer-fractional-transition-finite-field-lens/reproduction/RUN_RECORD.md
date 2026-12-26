# Build and Verification Record (1.0.0)

- **Version**: 1.0.0 (2026-12-17)
- **LaTeX engine**: `pdfTeX-1.40.24` (3-pass `pdflatex -interaction=nonstopmode main.tex`)
- **Output PDF**: `paper/Jung_2026_integer-fractional-transition-finite-field-identifiability.pdf` — 5 pages, A4 (`595.276 x 841.89 pts`), 0 errors, 0 warnings, 0 overfull hboxes
- **Dual-mode replay (`verification/verify_fractional_tracer_rigidity.py`)**:
  - `python3 -I -B verification/verify_fractional_tracer_rigidity.py` → exit 0, 48/48 PASS, stdout SHA-256 `fc7716b53d1cfc51fd092a2eb4f96f3620c541d7941cc200b1eda8d4d9c9d13a`
  - `python3 -I -B -O verification/verify_fractional_tracer_rigidity.py` → exit 0, 48/48 PASS, stdout SHA-256 `fc7716b53d1cfc51fd092a2eb4f96f3620c541d7941cc200b1eda8d4d9c9d13a` (0-byte diff)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25544380
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
