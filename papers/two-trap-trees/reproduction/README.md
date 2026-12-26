# Two Traps on Trees: Exact Values for S3 and S6, Bounds for S4, S5, and T3,2(eps), and Universal Multi-Trap Partition Guarantees

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.1.0 (December 2026)
Previous version (1.0.0): https://doi.org/10.5281/zenodo.25618939
Target reference: Salim Rostami, arXiv:2612.38048v1 (cs.DM, 22 Dec 2026)

## Corrections to Version 1.0.0
1. Removed the unrestricted claim that T(3,2) maximizes partition loss among all trees up to 10 vertices (false for weighted trees: the 4-vertex claw has ratio 37/35 > 19/18).
2. Replaced the literal-CDF wording for the S6 defense with the explicit compressed independent uniform two-trap placement measure mu*.

## Contents
- `two-trap-trees-1.1.0.pdf` — compiled manuscript (9 pp. US Letter)
- `paper/main.tex` — LaTeX source
- `verification/check_two_trap_independent.py` — verifier of record (exact rational arithmetic, 29/29 checks)
- `verification/verify_rostami_2612_38048.py` — algebraic check suite (60/60, FNV1A_64=f439e7beabef45f7; check 45 assumes the partition bound)
- `verification/verify_rostami_2612_38048.c` — ISO C99 port of the same algebraic check suite (60/60, byte-identical output)
- `verification/BoobyTrapTwoTraps.lean` — 18 integer-arithmetic lemmas only (not re-executed locally; Lean binary absent)
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/check_two_trap_independent.py
python3 -I -B verification/verify_rostami_2612_38048.py
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_rostami_2612_38048.c -o /tmp/verify_lm101 && /tmp/verify_lm101
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628286
