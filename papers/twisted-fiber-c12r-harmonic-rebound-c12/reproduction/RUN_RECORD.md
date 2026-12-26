# Run Record (1.0.0)

- Date: 2026-12-22
- Verification commands:
  - `python3 -I -B evidence/verify.py` (exit 0)
  - `python3 -I -B -O evidence/verify.py` (exit 0)
- Dual-mode output diff: `0 bytes`
- Key checks:
  - `AST_SELF_AUDIT=PASS viols=[]`
  - `WITNESS_SHA16=0ef0cdf9ea7951ec`
  - `PROFILES {'untwisted': [4, 4, 4], 'half_twist': [4, 2, 2], 'point_inv': [2, 2, 3]}`
  - `TOTALS untwisted=12 half_twist=8 point_inv=7`
  - `NEGATIVE_CONTROLS=PASS dmin_const= 0 dmin_sep= 0`
  - `SHARPNESS=PASS`
  - `OVERALL=PASS`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25510192
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
