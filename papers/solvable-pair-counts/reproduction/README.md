# Solvable-Pair Counts in Small Finite Lie Algebras

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
- **Status:** Preprint (Version 1.0.1)
- **Date:** December 25, 2026
- **Target paper:** Ismael Gutierrez, Tony Newton, and David A. Towers, *Divisibility of solvable-pair counts in finite Lie algebras*, [arXiv:2612.33011v1](https://arxiv.org/abs/2612.33011) [`math.RT`] (20 Dec 2026)

## Contents

- `paper/main.tex` — LaTeX source for the manuscript (v1.0.1).
- `paper/main.pdf` — Compiled PDF (Version 1.0.1).
- `verification/solvable_pair_count_checks.py` and `.c` — Identity checks, characteristic-2 enumerations (`S`, dim-4 extension `D4`, `W(1;3)'`, `sl_3(F_2)`, `M_2(F_2)`), and `psu_3(F_3)` Gram count (`TOTAL_FNV1A_64=e39cd798b921adde`, `--negative 1/2/3` fail with exit code 1). Note: `pgu_3(F_3) = 3,066,417` is hashed as a constant in this suite (and directly orbit-enumerated in `check_independent_solvable_pairs.py`). `Der(S) = 352` is not enumerated by this script.
- `verification/check_independent_solvable_pairs.py` — Standalone stdlib-only direct enumerator covering `W_1(5)(F_5)`, `sl_2(F_5)`, `sl_2(F_7)`, `sl_3(F_2)`, `M_2(F_2)`, `M_2(F_4)`, `psu_3(F_3)`, `pgu_3(F_3)`, and `gl_3(F_3)` (`A_3(3) = 2,106`).
- `verification/SolvablePairCounts.lean` — Lean 4.35.0 core `Init` file containing 12 arithmetic-identity theorems (not re-compiled locally in this environment because Lean is not installed).

## Reproduction

```bash
python3 -I -B verification/solvable_pair_count_checks.py
python3 -O -I -B verification/solvable_pair_count_checks.py
gcc -std=c99 -O2 -Wall -Wextra -o /tmp/spcc verification/solvable_pair_count_checks.c && /tmp/spcc
python3 -I -B verification/check_independent_solvable_pairs.py
```

Verify checksums:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617335

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25631166
