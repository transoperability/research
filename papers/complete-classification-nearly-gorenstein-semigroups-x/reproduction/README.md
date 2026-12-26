# Complete Classification of Nearly Gorenstein Semigroups in <x, x-d, x-1, x+1>

**Version:** 1.0.1 (December 22, 2026)  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF (US Letter).
- `verification/verify_self_w2_p01_oq62.py` — Pure-integer dual-mode verification script (standard library `sys` only; zero floats, zero divisions `/`, `//`, `%`, zero `assert` statements).
- `SHA256SUMS.txt` — SHA-256 checksums for package contents.

## Changelog
### Version 1.0.1 (post-release review)
- Corrected the `Even d >= 4, r = d` bullet in the proof of Theorem 2: removed the false general claim `delta == 3 (mod x)` (which holds only for `d = 4`) and replaced it with `delta > x` (noting `delta == 3 (mod x)` at `d = 4`, and `delta == d/2 + 1 (mod x)` verified at `d in {6,8,10,12}`, `m in {0,1}`).
- Scoped the closing lines of the Theorem 2 necessity proof, `At a Glance` ("Exact scope"), and Lemma 1 proof to distinguish the verified finite range (`3 <= d <= 14`, `4 <= p <= 21` in Gates 4 and 5; `d in [2,10]`, `p in [4,20]` in Gate 6) from the general all-`(p,d)` statement pending an algebraic derivation of `delta(p,d)`.
- Clarified Gate 4's pair count (96 non-symmetric pairs; the 12 `r = 0` pairs in the 108-pair box are excluded).
- Updated title-page header to `December 22, 2026 · Version 1.0.1`.

## Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq62.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq62.py
python3 -I -B -W error verification/verify_self_w2_p01_oq62.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25499141
