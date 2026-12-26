# Run Record — INTAKE-FLAG-08 (VITA 38) 1.0.0

Date: 2026-12-18 KST
Base: `1.0.0` (figure re-save only; zero manuscript, theorem, data, or verifier changes)

## Changes from 1.0.0

1. Re-saved `paper/FIG2_ALPHAFOLD_PLDDT_7475_COLLIDER_DECOMPOSITION.png` at `1600×850` (64-color indexed PNG, no dithering, `99,424` B vs `481,735` B in rc7) so the figure remains in place for `pdflatex` rebuilds while keeping the full ZIP `< 0.95 MB`.
2. Verified clean 2-pass `pdflatex` rebuild of `paper/main.tex` with the re-saved PNG (exit 0, 5 pages, `431,008` B). Kept `paper/main.pdf` byte-identical to `1.0.0`.
3. Updated `README.md` and `SHA256SUMS`.
4. All other 12 payload files (`paper/main.tex`, `paper/main.pdf`, 3 `.lean`, 4 `data/*.gz`, 3 Python verifiers) are byte-identical to `1.0.0`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25378747
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
