# Conditional Constants and Generalized Potentials for Shattering, Stars, and Thresholds

Companion source and verification files for:

**Henry Chan Jung** (B2AGI · TRANSOPERABILITY, `https://www.transoperability.com/`, `https://www.transoperability.org/`, ORCID `0009-0007-6512-3326`), *Conditional Constants and Generalized Potentials for Shattering, Stars, and Thresholds*, Version 1.0.1 (December 25, 2026).

Concept DOI: `https://doi.org/10.5281/zenodo.25615661` (prior v1.0.0: `https://doi.org/10.5281/zenodo.25615662`).

Primary reference: Steve Hanneke and Amirreza Shaeiri, *Shattering, Stars, and Thresholds*, `arXiv:2612.37345v1` (2026). All theorem, corollary, and proposition numbers follow the published PDF: Theorem 1, Proposition 2, Theorem 3, Corollary 4, Theorem 6, Theorem 7, and Proposition 19.

## Contents

- `paper.tex` / `paper.pdf` — manuscript (A4, compiled with `pdflatex`, v1.0.1).
- `verify_hanneke_shaeiri_vc_star_eh_20261223.py` — stdlib-only exact integer/rational arithmetic checker (digest `453c8bc7f38400df`, `STATUS=PASS_ALL`, `--negative 1..3` exit 1).
- `verify_hanneke_shaeiri_vc_star_eh_20261223.c` — float-free ISO C99 companion checker matching the same `453c8bc7f38400df` digest (`--negative 1..3` exit 1).
- `verify_hanneke_shaeiri_vc_star_eh_20261223.lean` — `Init`-only Lean 4 file with 14 theorems verifying the **arithmetic inequalities** (zero `sorryAx`; not recompiled here; does not formally prove the full `C = 110` or Erdős–Hajnal inductions).
- `check77.py` — independent small-case check (560 triples on 4 points, thresholds `L = 1, 2, 3`, 4-vertex weighted inequality across 64 graphs and weights `0..3` in pure Python — takes several minutes, and `4 - 2 sqrt(2) <= 293/250`).
- `CITATION.cff`, `LICENSE`, `SHA256SUMS`.

## Verifier Scope

The scripts certify the integer inequalities among the displayed constants; they do not certify the candidate-selection, four-way joining, or induction steps, which are proved (or, where indicated, stated conditionally) in the manuscript.

## Reproduction

```bash
python3 -I -S -B -W error verify_hanneke_shaeiri_vc_star_eh_20261223.py
python3 -O -W error verify_hanneke_shaeiri_vc_star_eh_20261223.py
python3 -I -S -B -W error verify_hanneke_shaeiri_vc_star_eh_20261223.py --negative 1
gcc -std=c99 -O2 -Wall -Wextra -Werror verify_hanneke_shaeiri_vc_star_eh_20261223.c -o /tmp/verify_lm42_c
/tmp/verify_lm42_c
/tmp/verify_lm42_c --negative 1
python3 -I check77.py   # slow: several minutes in pure Python
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25630917
