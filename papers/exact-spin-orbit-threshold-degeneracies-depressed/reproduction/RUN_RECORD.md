# Run Record

- Version: `1.0.0`
- Date: `2026-12-15`
- Verification commands:
  - `python3 -I -B evidence/verify.py`
  - `python3 -I -B -O evidence/verify.py`
- Output (byte-identical across `-I -B` and `-I -B -O`):
  `pos_checks=48 pos_fails=0 neg_rejected=4/4 total_fails=0 T6_Q0=4636440`
- AST 7-zero audit on `evidence/verify.py`:
  `AST_FLOATS=0 AST_DIVS=0 AST_ASSERTS=0 AST_TRY=0` (pure stdlib `json`, `pathlib`).
- LaTeX build: 3-pass `pdflatex` US Letter (`1275x1650` at 150 DPI, 4 pages, `NONZERO_BORDERS=0`, 0 Overfull/Undefined warnings).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25638083
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
