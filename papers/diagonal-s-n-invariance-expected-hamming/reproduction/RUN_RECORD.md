# Run Record

- Compiler: `pdflatex` (3-pass deterministic build with `SOURCE_DATE_EPOCH=1797312000`, `FORCE_SOURCE_DATE=1`)
- Verification: `python3 -I -B verification/verify.py` and `python3 -I -B -O verification/verify.py` (`DIFF=0`)
- AST 7-Zero Audit: `0/0/0/0/0/0/0`
- Output:
  `VERIFIED_ORDERS=3 RESULTS=[(2, 0, 1, 0, 1, 1, 1), (24, 1, 6, 1, 8, 8, 9), (1344, 295, 2002, 155, 1176, 1176, 1331)]`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25638203
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
