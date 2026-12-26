# Ultra-Stiff Coupling Collapses Both Twisted Seam Families in C12 Large-Grid 3D Morse Perfection (v1.0.0)

- Predecessor paper (concept DOI): `10.5281/zenodo.24780883`
- Scope: Three large perturbed grids `(6,4), (7,3), (7,4)` on $C_{12}$ mapping tori ($873$ nonconstant modes) at ultra-stiff vertical coupling `wz_base = 1000000`, plus an 11-point phase diagram across `[10000, 1000000]`.
- Main result: Non-monotonic three-phase transition culminating in collapse of both twisted seam families at `wz_base = 1000000` — `untwisted` stays invariant at `12/873` (`[4,4,4]`), `half_twist` drops to `4/873` (`[0,2,2]`), and `point_inv` drops to `4/873` (`[1,1,2]`).

## Files
- `c12-ultra-stiff-collapse-1.0.0.pdf` — compiled manuscript
- `c12-ultra-stiff-collapse-1.0.0.tex` — LaTeX source
- `evidence/verify.py` — strict pure-stdlib exact integer verifier (`pathlib`-only, zero floats, zero `/` or `//`, zero `assert`, stdout-only)
- `witnesses/c12_ultra_stiff_1e6_witnesses.json` — 20 certified witness eigenvectors (scale `10^11`) and brackets
- `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```sh
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```
Expected: exit 0, 0-byte diff between modes, `OVERALL=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509303
