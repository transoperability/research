# Run Record

## Deterministic Verification
- Command 1: `python3 -I -B verification/verify.py`
- Command 2: `python3 -I -B -O verification/verify.py`
- Result: `CELL_VS_ROW_PASS L0_4_cell_Z4=31/36 L0_5_cell_Z5=1561/10368 R_5_cell_Z5=29/144 L0_5_ratio_cell=18 R_5_ratio_cell=9 D10=1334961` (`DIFF=0`)

## Deterministic LaTeX Build
- Command: 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1`
- Output: `paper/main.pdf` (4 pages, 0 errors, 0 warnings, 0 overfull hboxes)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25638231
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
