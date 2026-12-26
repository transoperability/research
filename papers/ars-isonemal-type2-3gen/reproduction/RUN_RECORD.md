# Run Record (`1.0.2`)

- **Verifier**: `verification/verify_type2_3gen_h1.py` (pure Python 3 stdlib, AST zero check: `Div=0, FloorDiv=0, Mod=0, float=0, round=0, complex=0, assert=0, eval_exec=0`).
- **Dual-mode execution**: `/usr/bin/python3 -I -B` vs `/usr/bin/python3 -I -B -O` -> 0-byte diff, exit code 0:
  `TYPE2_3GEN_PASS checks=14 fails=0 n8_t2=2 n10_t1=0 n12_t2=0 n16_t2=16 n24_t2=60 no2gen=78/78 negative_control=1`
- **Manuscript build**: 3-pass `pdflatex` on `paper/main.tex` (see below for page count and log checks).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25548071
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
