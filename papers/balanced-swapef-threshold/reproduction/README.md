# Balanced Swap-Envy-Free Allocations at the Threshold $q = 2t + 1$: Small Numbers of Agents and Explicit Failure Bounds

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.1` (supersedes Version `1.0.0`, `doi:10.5281/zenodo.25555350`)  
**Concept DOI:** `10.5281/zenodo.25555349`  
**License:** CC-BY-4.0

## Overview

This package contains the manuscript, LaTeX source, exact-integer Python and ISO C99 verifiers, and companion pure-`Init` Lean 4 formalization establishing finite-$n$ existence thresholds and explicit failure bounds for balanced $t$-swap-envy-free allocations at the critical threshold $q = 2t + 1$ (Definition 11 and Theorem 4 of Cookson, de Raaij, Dupré la Tour, and Shah, `arXiv:2612.29275v1`, 17 Dec 2026).

## Contents

- `paper/balanced-swapef-threshold-1.0.1.pdf` — Compiled manuscript (A4, 7 pages).
- `paper/main.tex` — Self-contained LaTeX source.
- `verification/verify_balanced_swapef.py` — Pure standard-library Python 3.9+ exact-integer verifier (zero floats, zero `assert` statements; byte-identical to Version 1.0.0), certifying Theorems 1–4, Proposition 1, and both pure-integer failure bounds ($n \ge 22{,}529$ and $n \ge 19{,}729$).
- `verification/verify_balanced_swapef.c` — Independent pure-integer ISO C99 verifier (zero floating-point operations; byte-identical to Version 1.0.0).
- `verification/BalancedSwapEF.lean` — Companion pure-`Init` Lean 4 formalization (zero Mathlib, zero `sorry`; byte-identical to Version 1.0.0).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Exact build and verification record.
- `SHA256SUMS.txt` — SHA-256 checksums for all 9 package files.

## Reproducing the Verification

```bash
python3 -I -S -B -W error verification/verify_balanced_swapef.py
python3 -O -I -S -B -W error verification/verify_balanced_swapef.py
python3 -I -S -B -W error verification/verify_balanced_swapef.py --negative
gcc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_balanced_swapef.c -o /tmp/verify_swapef_o3 && /tmp/verify_swapef_o3
gcc -std=c99 -O1 -fsanitize=undefined -Wall -Wextra -Werror verification/verify_balanced_swapef.c -o /tmp/verify_swapef_ubsan && /tmp/verify_swapef_ubsan
sha256sum -c SHA256SUMS.txt
```

Expected Python stdout (exit code `0`, empty stderr, byte-identical across both modes):

```text
BALANCED_SWAPEF_VERIFIER_PASS j63=19/20 n5=1680/420420 j84=35/0/41 lll=3,24,317,4473,64879 ub=22529/19729 neg=4/4
```

Expected Python `--negative` stdout (exit code `2`, empty stderr):

```text
NEGATIVE_REJECTED: n=6 violates n(n-1) <= C(6,3) (30 > 20)
```

Concept record: https://doi.org/10.5281/zenodo.25555349 (Version 1.0.0: https://doi.org/10.5281/zenodo.25555350)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651209
