# Twisted-Fiber C_{12r} Harmonic Rebound in C12 Large-Grid 3D Morse Perfection up to wz_base = 10^8: Certified Lower Bounds (v1.0.4)

- Concept DOI: `10.5281/zenodo.25510191`
- Previous versions: `1.0.3` (`10.5281/zenodo.25774700`), `1.0.2` (`10.5281/zenodo.25737659`), `1.0.1` (`10.5281/zenodo.25696834`), `1.0.0` (`10.5281/zenodo.25510192`)
- Keywords: 3D mapping torus, C12 fiber, twisted-fiber decomposition, cycle bundle, certified lower bounds, point inversion, asymptotic coupling, cubical lower-star Morse, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT
- Scope: Three large perturbed grids `(6,4), (7,3), (7,4)` on C12 mapping tori (`873` nonconstant modes per seam family) at `wz_base = 100000000`. Certifies lower bounds only (`>= 12`, `>= 8`, `>= 7`, with `861/865/866` unexcluded modes per family; no upper-bound certificate is provided).

## Files
- `c12-twisted-fiber-1e8-1.0.4.pdf` — compiled A4 manuscript (3 pages, 135290 bytes, SHA-256 `9a9e91c983acb1dd8026d9cca46f137b5def1d33f16f10a08468db2f87122b8b`)
- `c12-twisted-fiber-1e8-1.0.4.tex` — LaTeX source (19991 bytes, SHA-256 `17827f53cdc5debd507b5cad2d13dffb78531d48566bfa5853eb62e3dadf420f`)
- `evidence/verify.py` — strict pure-stdlib exact integer verifier (`pathlib`-only, zero floats, zero `/` or `//`, zero `assert`, stdout-only, cleared degree-6 Davis-Kahan inequality with `norm2 * norm2` factor, 26-neighbor `min_edge_diff_c12`, `--negative` exits 1, unknown args exit 2; 14869 bytes, SHA-256 `38879712c24ddd5fa88d087f9992c6e36d06bfbea53c32e08f57b326ca405508`, unchanged from v1.0.2/v1.0.3)
- `witnesses/c12_twisted_fiber_1e8_witnesses.json` — 27 certified witness eigenvectors (refined to integer scale `10^30`) and brackets (243900 bytes, SHA-256 `847fbace45a1d0324409c491fa5fa7f70a4837f602f77ad123fdb237bf4dc852`, unchanged from v1.0.2/v1.0.3)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```sh
sha256sum -c SHA256SUMS
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -W error -O evidence/verify.py
python3 -I -S -B -W error evidence/verify.py --negative   # expected exit 1
python3 -I -S -B -W error evidence/verify.py --bogus      # expected exit 2
```
Expected: exit 0 for normal and `-O` runs, 0-byte diff, `OVERALL=PASS`.

License: CC-BY-4.0

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25872774
