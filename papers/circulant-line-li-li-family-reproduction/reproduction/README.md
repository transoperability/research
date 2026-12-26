# The Circulant-Line Family Behind the Fifteen-Vertex Li–Li Counterexample

**Author:** Henry Chan Jung (`0009-0007-6512-3326`)  
**Affiliation:** B2AGI · TRANSOPERABILITY (`www.transoperability.com` · `www.transoperability.org`)  
**Version:** 1.0.1 (25 December 2026)  
**Concept DOI:** `10.5281/zenodo.25613847` (supersedes v1.0.0 `10.5281/zenodo.25613848`)

## Contents
- `paper/main.tex` — LaTeX source (US Letter)
- `paper/main.pdf` — Compiled PDF manuscript (7 pages)
- `evidence/verify_circulant_li_li.py` — Read-only pure-rational (`fractions.Fraction`) verifier certifying the `P M_ZLL P = M_ZLL` symmetry, transfer matrices on the verified range, finite-frame rate arithmetic (`2B/(2B+6m-2)`) and `B` minimality, path-flow certificates (`m = 3..7`), and the exhaustive scans over `4 <= N <= 14` (`3,003` ordered triples) and `N = 15` (`1,092` ordered triples)
- `SHA256SUMS` — Deterministic SHA-256 manifest
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`

## Reproducibility
```bash
python3 -I -S -B -W error evidence/verify_circulant_li_li.py
python3 -I -S -B -O -W error evidence/verify_circulant_li_li.py
python3 -I -S -B -W error evidence/verify_circulant_li_li.py --negative
python3 -I -S -B -W error evidence/verify_circulant_li_li.py --mutate 1
```
The first two runs produce byte-identical output (`STATUS: PASS`, `CHECKS_TOTAL: 457`, `FAILURES_COUNT: 0`, `AST_VIOLATIONS: 0`, `M_ZLL_PMP_SYMMETRY: True`, `SCANNED_ORDERED_TRIPLES_N4_14: 3003`, `SCANNED_ORDERED_TRIPLES_N15: 1092`, `UNIQUE_HIT_N15: [(15, (1, 6, 4))]`, `GLOBAL_MIN_UPPER_BOUND: m=7 (N=21, D=(1,6,8)), r_route=22/23 < 27/28`). The `--negative` run injects a false gap at `m = 4` and exits with code `1`; `--mutate 1..4` each exit with code `1`; unknown flags are rejected with exit code `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618386
