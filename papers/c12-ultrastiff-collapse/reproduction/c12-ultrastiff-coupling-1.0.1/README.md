# Ultrastiff Fiber Coupling: Certified Twisted-Seam Witness Counts Fall to 4 in C12 Large-Grid 3D Morse Perfection

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com · https://www.transoperability.org, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (25 December 2026)
Concept DOI: https://doi.org/10.5281/zenodo.25615154
Builds on: 1.0.1 https://doi.org/10.5281/zenodo.25544896 · 1.0.0 https://doi.org/10.5281/zenodo.25507206

## Summary

Extends the stiff-coupling study (`w_{z,base} = 10^5`) to `w_{z,base} = 10^6` across the three perturbed grids `(6,4)`, `(7,3)`, `(7,4)` with `C_12` fiber (`873` nonconstant modes). Certified `(1,3,3,1)` witness counts (lower bounds; unlisted modes are not excluded):

- untwisted (id, Q- and F_2-perfect): 12/873 (1.37%), `[4, 4, 4]`
- half_twist (Q- and F_2-perfect): 4/873 (0.46%), `[0, 2, 2]` (-10 vs. `10^5`)
- point_inv (F_2-perfect only): 4/873 (0.46%), `[1, 1, 2]` (-4 vs. `10^5`)

Because no upper-bound certificate excludes unlisted modes, dominance of the exact counts is not proved. An exploratory full-spectrum float64 sweep (`evidence/sweep_float64.py`) checks all `873` nonconstant modes across `w_{z,base}` in `{1e4, 1e5, 2e5, 5e5, 1e6}` and finds no `(1,3,3,1)`-perfect mode above index `39`.

## Replay

```bash
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -O -W error evidence/verify.py
python3 -I -S -B -W error evidence/verify.py --negative
```

Expected output: `OVERALL=PASS`, `PROFILE_CHECK=PASS`, `WITNESS_SHA16=5d9095b6fc2fba54`, `20/20` witnesses certified, 0-byte diff between standard and `-O` mode; `--negative` catches `3/3` witness mutations and exits with status `1`; unknown flags exit with status `2`.

The exploratory float64 sweep requires NumPy:

```bash
python3 evidence/sweep_float64.py
```

## Contents

- `c12-ultrastiff-coupling-1.0.1.pdf` — 3-page A4 preprint
- `c12-ultrastiff-coupling-1.0.1.tex` — LaTeX source
- `evidence/verify.py` — pure-stdlib exact integer verifier (scaled LDL^T, Neumann/Weyl residual, homogeneous Davis-Kahan inequality, 3D octahedron lower-star link counts, 3-mutation `--negative` CLI)
- `evidence/sweep_float64.py` — exploratory full-spectrum float64 sweep script (requires NumPy)
- `evidence/sweep_float64_out.txt` — logged stdout of `evidence/sweep_float64.py`
- `witnesses/c12_large_grid_wz1e6_witnesses.json` — 20 refined witnesses at integer scale 10^18 (witness generation script is not archived and is not relied upon by the verifier)
- `README.md`, `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626543
