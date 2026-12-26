# How far does the genus-one balancing inequality for Witten r-spin numbers reach?

Author: Henry Chan Jung · Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326
Project URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.0 · December 26, 2026

## Contents

- `paper/main.pdf` — manuscript (Theorems 1–3, Lemma 4, Remark 5).
- `paper/main.tex` — LaTeX source.
- `src/verify_liu_wei_xu_witten_rspin_genus1.py` — standalone pure-integer Python verifier.
- `src/verify_liu_wei_xu_witten_rspin_genus1_c99.c` — matching C99 verifier.
- `src/liu_wei_xu_witten_rspin_genus1.lean` — Lean 4.35.0 formalization of algebraic identities and finite witnesses (`T01`–`T10`, not the geometric Witten r-spin numbers themselves).
- `checks/` — independent Python checks (`independent_check.py`, `probe_paper_scheme.py`, `genus0_remark_check.py`) and recorded outputs.
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Replay

```sh
shasum -a 256 -c SHA256SUMS
python3 -I -B src/verify_liu_wei_xu_witten_rspin_genus1.py
gcc -std=c99 -O2 -Wall -Wextra -Werror src/verify_liu_wei_xu_witten_rspin_genus1_c99.c -o /tmp/verify_rspin && /tmp/verify_rspin
```

Both Python and C99 print identical output ending in `FNV1A_64=1a7008acb889ca3c` (exit 0).

## Primary reference

Kefeng Liu, Kaige Wei, and Hao Xu, *Two conjectures on Lorentzian polynomial and balancing inequality for Witten r-spin numbers*, https://arxiv.org/abs/2612.38730 (v1, 23 December 2026). All theorem, lemma, equation, and section numbers follow the printed PDF of v1; re-check if a v2 revision is released.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643635
