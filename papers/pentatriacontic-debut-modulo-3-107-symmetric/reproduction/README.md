# The Pentatriacontic Debut Modulo $3^{107}$

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.1 · 25 December 2026

## Contents
- `paper/main.tex` — LaTeX manuscript (4 pages, A4)
- `paper/main.pdf` — Compiled PDF manuscript
- `paper/generate_fig.py` — Vector figure generator (`pathlib`, no `os` import)
- `paper/fig1_pentatriacontic_3p107.pdf` — 2×2 valuation profile figure
- `verification/verify_mod1127130637840908780976740490797413723399509150616187_pentatriacontic.py` — Standalone read-only pure-stdlib exact verifier (`math`, `sys`; zero floats, asserts, eval/exec, or file writes)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod1127130637840908780976740490797413723399509150616187_pentatriacontic.py
python3 -I -B -O verification/verify_mod1127130637840908780976740490797413723399509150616187_pentatriacontic.py
```
Adversarial mutation tests (`--mutate 1`, `--mutate 2`, `--mutate 3`) exit with status code `1`. Invalid CLI arguments exit with status code `2` and print a usage message to `stderr`.

Concept DOI: https://doi.org/10.5281/zenodo.25539134 · Version 1.0.0 archive: https://doi.org/10.5281/zenodo.25539135

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627268
