# Shifted Point-Inversion Involutions in 3D Torus Cubical Complexes (v1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, transoperability.com · .org, ORCID: 0009-0007-6512-3326)
Previous public version (1.0.1): doi:10.5281/zenodo.25507152

## Contents
- `shifted-inversion-3d-perfection-1.0.2.tex` / `.pdf`: Manuscript (v1.0.2).
- `evidence/verify.py`: Pure-stdlib, read-only, exact integer/`Fraction` verifier (zero floats, zero `/` or `//`, zero `assert`).
- `witnesses/shifted_inversion_3d_witnesses.json`: 22 scale-$10^{16}$ positive witnesses for the two half-period shifts (SHA16: `5572b9ad26383722`).
- `witnesses/shifted_inversion_3d_all_modes.json`: All 382 nonconstant mode witnesses (191 per half-period shift) with shared rational boundary points (SHA16: `0cbba3129c0f7848`).
- `witnesses/shifted_inversion_3d_other_shifts.json`: 18 certified witnesses for non-half-period shifts `(4,3):(3,1)`, `(5,3):(0,0)`, `(5,4):(0,1)`, `(6,3):(5,2)` (SHA16: `cc46cc8c5764a84b`).
- `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```
Both modes produce identical stdout ending in `OVERALL=PASS` (0-byte diff).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639970
