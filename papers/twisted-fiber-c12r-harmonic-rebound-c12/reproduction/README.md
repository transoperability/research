# Twisted-Fiber C_{12r} Harmonic Rebound in C12 Large-Grid 3D Morse Perfection up to wz_base = 10^8 (v1.0.0)

- Predecessor paper (concept DOI): `10.5281/zenodo.24780883`
- Scope: Three large perturbed grids `(6,4), (7,3), (7,4)` on $C_{12}$ mapping tori ($873$ nonconstant modes) at ultra-asymptotic vertical coupling `wz_base = 100000000`, with a five-order-of-magnitude phase diagram across `[10000, 100000000]` and the exact twisted-fiber cycle-bundle $L_{\mathrm{fiber}}(\phi)=\bigoplus L(C_{12r})$ mechanism.
- Main result: Explains the revived twisted-seam modes via the exact first harmonics $4\sin^2(\pi/24)\approx 0.068148$ ($C_{24}$) and $4\sin^2(\pi/84)\approx 0.005592$ ($C_{84}$), uncovers a second rebound in `point_inv` from `3/873` (`[0,2,1]` at `10^7`) to `7/873` (`[2,2,3]` at `10^8`), and certifies all `27` witnesses (`untwisted = 12 [4,4,4] > half_twist = 8 [4,2,2] > point_inv = 7 [2,2,3]`).

## Files
- `c12-twisted-fiber-1e8-1.0.0.pdf` — compiled manuscript
- `c12-twisted-fiber-1e8-1.0.0.tex` — LaTeX source
- `evidence/verify.py` — strict pure-stdlib exact integer verifier (`pathlib`-only, zero floats, zero `/` or `//`, zero `assert`, stdout-only)
- `witnesses/c12_twisted_fiber_1e8_witnesses.json` — 27 certified witness eigenvectors (scale `10^11`) and brackets
- `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```sh
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```
Expected: exit 0, 0-byte diff between modes, `OVERALL=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510192
