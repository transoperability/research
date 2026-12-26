# Stiff Fiber Coupling Reverses Certified Seam-Family Dominance in C12 Large-Grid 3D Morse Perfection (v1.0.4)

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY / www.transoperability.com · www.transoperability.org / ORCID 0009-0007-6512-3326
Concept DOI: `10.5281/zenodo.25507205` (https://doi.org/10.5281/zenodo.25507205)
Previous public versions: 1.0.3 (`doi:10.5281/zenodo.25637188`), 1.0.2 (`doi:10.5281/zenodo.25616670`), 1.0.1 (`doi:10.5281/zenodo.25544896`), 1.0.0 (`doi:10.5281/zenodo.25507206`)

## Scope
- Three large perturbed grids `(6,4), (7,3), (7,4)` on C12 mapping tori (873 nonconstant modes) at stiff vertical coupling `wz_base = 100000`.
- Certified witness counts (lower bounds; unlisted modes are not excluded): `half_twist` `14/873` (`[6,4,4]`, Q- and F2-perfect), `untwisted` `12/873` (`[4,4,4]`, Q- and F2-perfect), `point_inv` `8/873` (`[2,4,2]`, F2-perfect only; Q Betti `(1,1,1,1)`).

## Files
- `c12-stiff-coupling-reversal-1.0.4.pdf` / `.tex` — compiled manuscript and LaTeX source (v1.0.4)
- `evidence/verify.py` — strict pure-stdlib exact integer verifier (zero floats, zero `/` or `//`, zero `assert`, stdout-only) with homogeneous Davis-Kahan check, scale consistency check, 4-mutation negative controls, and `--negative` CLI mode
- `witnesses/c12_large_grid_wz1e5_witnesses.json` — 34 refined certified witness eigenvectors (integer scale `10^18`, `WITNESS_SHA16=936590bab91d677b`) and base layer weights `wh, wv`
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```sh
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -O -W error evidence/verify.py
python3 -I -S -B -W error evidence/verify.py --negative
```
Expected: exit 0, 0 stderr bytes, 0-byte diff between standard and `-O` modes, `NEGATIVE_CONTROLS=PASS dmin_const= 0 dmin_sep= 0 mutations=4/4`, `PROFILE_CHECK=PASS`, `OVERALL=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641375
