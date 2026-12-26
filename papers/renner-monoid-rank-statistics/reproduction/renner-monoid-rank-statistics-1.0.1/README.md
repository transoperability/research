# Rank and cycle statistics for colored rook monoids and the symplectic Renner monoid

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY (`www.transoperability.com` · `www.transoperability.org`)  
**ORCID:** `0009-0007-6512-3326`  
**Version:** 1.0.1 (December 25, 2026)  
**Concept DOI:** https://doi.org/10.5281/zenodo.25614827 (prior version 1.0.0: https://doi.org/10.5281/zenodo.25614828)

## Contents
- `renner-monoid-rank-statistics-1.0.1.pdf` — compiled manuscript (A4)
- `paper.tex` — LaTeX source
- `RennerRank.lean` — Lean 4.35.0 (`Init` only, 12 ring/rank-gap identities over `Int` and numeric checks; Theorem 7 renamed `symplectic_rank_gap_internal_zero`)
- `renner_rank_checks.py` — pure Python 3 stdlib exact verifier
- `check_independent_renner_rank.py` — independent Python 3 checker (symplectic monoid from Koo–Li def for $n \le 4$, $W(B_r)$ BFS for $r \le 5$)
- `renner_rank_checks.c` — ISO C99 pure-integer verifier
- `CITATION.cff`, `LICENSE`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -S -B -W error renner_rank_checks.py
python3 -I -S -B -W error -O renner_rank_checks.py
python3 -I -S -B -W error check_independent_renner_rank.py
python3 -I -S -B -W error -O check_independent_renner_rank.py
gcc -std=c99 -O2 -Wall -Wextra -Werror renner_rank_checks.c -o check_c && ./check_c
```
Both Python and C outputs match `TOTAL_FNV1A_64=79c303528c2f6d2e`.

## Negative Controls
```bash
python3 -I -S -B -W error renner_rank_checks.py --negative 1
python3 -I -S -B -W error renner_rank_checks.py --negative 2
python3 -I -S -B -W error renner_rank_checks.py --negative 3
python3 -I -S -B -W error check_independent_renner_rank.py --mutate 1
python3 -I -S -B -W error check_independent_renner_rank.py --mutate 2
python3 -I -S -B -W error check_independent_renner_rank.py --mutate 3
python3 -I -S -B -W error check_independent_renner_rank.py --mutate 4
```
Each negative control exits nonzero.

## Lean Check (requires Lean 4.35.0)
```bash
lean -DwarningAsError=true RennerRank.lean
```
Note: Lean was not installed in the build environment for 1.0.1, so `RennerRank.lean` was updated for Theorem 7 naming and comment accuracy only and was not re-compiled during this revision.

## Acknowledgments
We thank Persi Diaconis and Anders Lindroth (`arXiv:2612.29719v1`), and credit the structural results of Li–Renner (2003), Li–Li–Cao (2006), Koo–Li (`arXiv:2610.05396`), Mazorchuk–Srivastava (2022), and Björner–Brenti (2005).

## Use of AI tools
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626364
