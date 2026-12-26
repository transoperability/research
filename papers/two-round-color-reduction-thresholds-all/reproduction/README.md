# Explicit Pi_1.5 Tables and Fact-Conditioned Profile Analysis for Two-Round Color Reduction Thresholds (Delta >= 4)

Version: 1.0.3
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Concept DOI: 10.5281/zenodo.25570584
Date: December 25, 2026

## Contents
- `paper/two_round_color_reduction_1.0.3.pdf` — Compiled manuscript (7 pages).
- `paper/main.tex` — LaTeX source.
- `code/verify_two_round_color_reduction.py` — Exact integer verifier (zero floats, zero asserts).
- `code/verify_two_round_color_reduction.c` — Independent C99 verifier (byte-identical output).
- `code/check_independent_color_reduction.py` — Independent checker sweeping 6 <= Delta <= 40 (`--mutate 1..4`; invalid modes exit 2).
- `lean/TwoRoundColorReduction.lean` — Pure Init Lean 4.35.0 source (731 lines; uncompiled in build environment; no sorry/admit/axiom declarations).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -S -B -W error code/verify_two_round_color_reduction.py
python3 -I -S -B -O -W error code/verify_two_round_color_reduction.py
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_two_round_color_reduction.c -o /tmp/verify_c && /tmp/verify_c
python3 -I -S -B -W error code/check_independent_color_reduction.py
```

Expected digest: `ALL_PASS`, `TOTAL_FNV1A_64=e242b5c979dd3b11`.

Prior published version: https://doi.org/10.5281/zenodo.25607138

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617111
