# Reachable Parity Labelings, Lagrange Transpose Duality, and Non-Locality of (n, d, J(P))

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Website: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.1 (2026-12-24)
Target reference: Einar Steingrímsson, arXiv:2612.37690v1 (math.CO, 14 pp.)

## Contents
- `main.tex` — LaTeX source
- `area_bounce_parity_labels_1.0.1.pdf` — compiled PDF (Version 1.0.1)
- `figures/fig_gl_distributions.pdf` — Figure 1 (GL_3/GL_4 distributions & alien/collision counts)
- `verification/verify_area_bounce_lagrange_lu_parity.py` — exact pure-Python verifier (n <= 6, FNV-1a `bb110d558bcf344c`)
- `verification/verify_area_bounce_lagrange_lu_parity.c` — C99 verifier synchronized byte-for-byte with Python
- `verification/verify_area_bounce_lagrange_lu_parity.lean` — Lean 4 source (12 theorems, no `sorry` in text; not compiled — `lean` binary absent in verification sandbox; `thm05--07` assume the combinatorial step, `thm11` uses a hand-entered `Phi` table, `thm12` multiplies hand factors; see Table 3)
- `verification/check_independent_area_bounce_parity_labels.py` — independent enumerator covering n <= 7 (including the 52-digit Q1 count and 400 GL_5(F_2) samples)
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Quick Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_area_bounce_lagrange_lu_parity.py
python3 -I -B -O verification/verify_area_bounce_lagrange_lu_parity.py
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic verification/verify_area_bounce_lagrange_lu_parity.c -o /tmp/lm46_c && /tmp/lm46_c
python3 -I -B verification/check_independent_area_bounce_parity_labels.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25579509 (previous release v1.0.0: https://doi.org/10.5281/zenodo.25579510)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25608583
