# Out-of-Sample Twisted-Fiber C_{12r} Certification on (8,3) and (9,3) Grids at wz_base = 10^8 (v1.0.0)

- Predecessor paper (concept DOI): `10.5281/zenodo.24780883`
- Scope: Out-of-sample generalization of the $C_{12}$ twisted-fiber cycle-bundle mechanism to two new larger grids `(8,3)` ($n=288$) and `(9,3)` ($n=324$, `610` nonconstant modes total) at `wz_base = 100000000`, plus an exploratory higher-harmonic scan (`idx 20..79`) on `(6,4), (7,3), (7,4)`.
- Main result: Zero higher-harmonic ($q \ge 2$) modes found in `idx 20..79`; both `C_24` (`0.068148`) and `C_108` (`0.003384`) bands match measured ratios on `(8,3)` and `(9,3)`, and `half_twist` strictly beats `untwisted` even at `10^8`: `6/610 [4,2] > 4/610 [2,2] = 4/610 [2,2]`.

## Files
- `c12-out-of-sample-8x3-9x3-1.0.0.pdf` — compiled manuscript
- `c12-out-of-sample-8x3-9x3-1.0.0.tex` — LaTeX source
- `evidence/verify.py` — strict pure-stdlib exact integer verifier (`pathlib`-only, zero floats, zero `/` or `//`, zero `assert`, stdout-only)
- `witnesses/c12_8x3_9x3_1e8_witnesses.json` — 14 certified witness eigenvectors (scale `10^11`) and brackets
- `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```sh
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```
Expected: exit 0, 0-byte diff between modes, `OVERALL=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510243
