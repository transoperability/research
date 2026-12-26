# Noncommutative Sprout Sequences for Record Compositions, Global S-/R-Integrality, and Closed Forms for (2n)! A_n

Version 1.0.1 (23 December 2026)
Author: Henry Chan Jung (ORCID https://orcid.org/0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)

## Contents

- `noncommutative-sprout-record-compositions-1.0.1.pdf`: compiled 5-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `figures/fig1_ncsym_phase_transitions.png`: 300 DPI dual-panel Figure 1.
- `code/verify_stanley_2605_sprout.py` and `.c`: exact rational and exhaustive C99 verifiers (including all 51,973 alternating permutations up to S_10).
- `code/check_record_compositions.py`: independent enumeration check against Theorem 1 (n = 2..5).
- `code/verify_s_integrality_and_4col.py` and `.c`: verifiers for Theorems 2-4 and 7 (including Poly33 and Poly4 on 224/224 grid points each).
- `lean/Stanley2605SproutNcSymHExp.lean` and `lean/SproutSIntegralityAnd4Col.lean`: companion pure-Init Lean 4 source files (note: `lean` is not installed in the packaging environment; prior Lean 4.35.0 compilation passed `-DwarningAsError=true` with exit 0 and zero `sorryAx`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error code/verify_stanley_2605_sprout.py
python3 -O -I -S -B -W error code/verify_stanley_2605_sprout.py
python3 -I -S -B -W error code/verify_s_integrality_and_4col.py
python3 -O -I -S -B -W error code/verify_s_integrality_and_4col.py
python3 -I -B code/check_record_compositions.py
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_stanley_2605_sprout.c -o /tmp/v1 && /tmp/v1
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_s_integrality_and_4col.c -o /tmp/v2 && /tmp/v2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25558628

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618944
