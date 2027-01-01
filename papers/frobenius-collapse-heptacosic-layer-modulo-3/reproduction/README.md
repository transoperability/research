# Complete support modulo 243 and exact closure of a 3-adic series (Version 1.0.7)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Concept DOI: https://doi.org/10.5281/zenodo.25540196
Prior released versions: 1.0.6 (https://doi.org/10.5281/zenodo.25740694), 1.0.5 (https://doi.org/10.5281/zenodo.25695306), 1.0.4 (https://doi.org/10.5281/zenodo.25680778), 1.0.3 (https://doi.org/10.5281/zenodo.25669448), 1.0.2 (https://doi.org/10.5281/zenodo.25615190), 1.0.0 (https://doi.org/10.5281/zenodo.25540197)

## Contents
- `paper/main.tex` — LaTeX source (29510 B, SHA-256 `4941c84f4b38553771a5c980bb8ccae442d81578e39484d87056f39e9a472042`)
- `paper/main.pdf` — Compiled manuscript (172980 B, 6 pages A4, SHA-256 `0090bc0926c0aa718413b2135a24011e2c1e48590ffe6b9a09e07178bbc98d07`)
- `paper/fig1_heptacosic_3p82.pdf` and `paper/generate_fig.py` — Figure 1 and generator
- `verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py` — Standalone pure-integer / `fractions` verifier (25812 B, SHA-256 `e70e63c77f51b87e63d38ecf4ea500a50f8e4cd4db13aa73182744757033b4fe`)
- `RUN_RECORD.md` — Verification run record
- `CITATION.cff` — Citation metadata (version 1.0.7)
- `CHANGELOG.md` — Version history
- `SHA256SUMS` — SHA-256 manifest of all files except itself

## Reproduction
```bash
python3 -I -B verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py
python3 -I -B -O verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py
```
Both modes exit `0` with byte-identical output: `passed=136 failed=0` (stdout SHA-256 `9bad32044279e86381eeb8eacfb7f300a2ade5c7ae491d7d37850bb9fcce3950`).
Mutation controls: `--negative`, `--mutate 1`, `--mutate 2`, `--mutate 3` each exit `1` (`passed=135 failed=1`). Unknown arguments exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25870580
