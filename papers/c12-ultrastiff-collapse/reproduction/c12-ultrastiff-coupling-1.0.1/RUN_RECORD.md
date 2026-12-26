# Run Record

- Package: `c12-ultrastiff-coupling-1.0.1`
- Date: `2026-12-25`
- Author: `Henry Chan Jung` (ORCID `0009-0007-6512-3326`)
- Concept DOI: `10.5281/zenodo.25615154`
- Builds on: `10.5281/zenodo.25544896` (v1.0.1), `10.5281/zenodo.25507206` (v1.0.0)
- Witness file: `witnesses/c12_large_grid_wz1e6_witnesses.json` (unchanged; 110,745 bytes; `WITNESS_SHA16=5d9095b6fc2fba54`; full SHA-256 `5d9095b6fc2fba543343a4212c6980d4ca6d574f9bb7191855adeea8cc481163`)

## Verification Commands & Outcomes

1. `python3 -I -S -B -W error evidence/verify.py`
   - Exit: `0`, stderr: `0` bytes
   - `AST_SELF_AUDIT=PASS viols=[]`
   - `WITNESS_SHA16=5d9095b6fc2fba54`
   - `PROFILES {'untwisted': [4, 4, 4], 'half_twist': [0, 2, 2], 'point_inv': [1, 1, 2]}`
   - `TOTALS untwisted=12 half_twist=4 point_inv=4`
   - `NEGATIVE_CONTROLS=PASS dmin_const= 0 dmin_sep= 0`
   - `PROFILE_CHECK=PASS`
   - `OVERALL=PASS`
2. `python3 -I -S -B -O -W error evidence/verify.py`
   - Exit: `0`, stderr: `0` bytes, diff vs. standard mode: `0` bytes
3. `python3 -I -S -B -W error evidence/verify.py --negative`
   - Exit: `1`, `NEGATIVE_MUTATIONS_CAUGHT=3/3` (sign flip, `lo`/`hi` shift by `-gamma0`, variant swap)
4. `python3 -I -S -B -W error evidence/verify.py --bogus`
   - Exit: `2` (unknown arguments rejected on stderr)
5. `python3 evidence/sweep_float64.py > evidence/sweep_float64_out.txt`
   - Full-spectrum float64 sweep over all `873` nonconstant modes at `w_{z,base}` in `{10000, 100000, 200000, 500000, 1000000}`
   - `GLOBAL_MAX_PERFECT_INDEX=30`
   - `NO_PERFECT_MODE_ABOVE_39=PASS`
6. `pdflatex` 3-pass compile of `c12-ultrastiff-coupling-1.0.1.tex`
   - Output: `3` pages, A4 (`595.276 x 841.89 pts`), `375,937` bytes
   - `0` Overfull, `0` Underfull, `0` undefined, `0` Warning

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25626543
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
