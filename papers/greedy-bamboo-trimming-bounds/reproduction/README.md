# Greedy Bamboo Garden Trimming: Stronger Lower Bounds, a 23-Bamboo Witness Above 2.076, and Formal n <= 3 Optimality

**Author:** Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.1.1  
**Concept DOI (all versions):** https://doi.org/10.5281/zenodo.25622564  
**Previous Version:** https://doi.org/10.5281/zenodo.25628755 (Version 1.1.0)  
**Web:** https://transoperability.com | https://transoperability.org

## Overview

This reproduction archive accompanies Version 1.1.1 of the manuscript building on Jasińska and Kuszmaul (`arXiv:2612.39661v1`; earlier appearing in Jasińska, Kuszmaul, and Lee, `arXiv:2602.18610v1`):

- **Proposition A:** Greedy's worst-case backlog is at least $67{,}437/30{,}931 pprox 2.18024$ (`k6`, $n = 5903$, $t = 40{,}583$, zero distinct-rate ties up to peak, exact backlog certified by cycle closure under both tie rules), improving on Version 1.0.0's $2.16946$ and Jasińska--Kuszmaul's $2.076$; `k5` ($n = 2729$) attains $306{,}625/141{,}252 pprox 2.17077$.
- **Proposition B:** `inst23` ($n = 23$) reaches exact backlog $11{,}820/5679 = 3940/1893 pprox 2.08135 > 2.076$ at $t = 196$; `inst18` ($n = 18$) reaches $5420/2655 = 1084/531 pprox 2.04143$; exact backlogs of Version 1.0.0's $n = 10$ ($12{,}800/6331$) and $n = 7454$ ($8{,}284{,}995/3{,}818{,}921$) instances are certified by cycle closure.
- **Proposition C:** Complete Lean 4 formal proof (`BambooGreedySlingshot.lean`, `T02`--`T04`) that Greedy never exceeds backlog $2$ for $n \le 3$ under any tie-breaking rule, confining $4 \le n^* \le 10$.
- **Proposition D:** Delay $L \le 2$ impossibility, $L = 3$ witness ($n = 1128$, $25{,}681/12{,}400 pprox 2.07105$), elementary telescoping bound, and heuristic single-pool continuum ceiling $1/(1 - \Omega) pprox 2.3102$.

## Archive Contents

- `Jung_2026_greedy-bamboo-trimming-bounds.pdf` — Compiled manuscript (Version 1.1.1, A4).
- `main.tex` — LaTeX source.
- `fig_bamboo_backlog.pdf` — Two-panel overview and `k6` staircase figure.
- `fig_inst23_window.pdf` — Exact six-step peak window figure for `inst23`.
- `raw/make_fig_bamboo.py` — Script that regenerates `fig_bamboo_backlog.pdf` and `fig_inst23_window.pdf`.
- `check_staircase_independent.py` — Verifier of record (25 exact checks; explicit-array and pool simulators under both tie rules, cycle closure, bounded small-$n$ checks, rational brackets, and strict CLI argument rejection).
- `verify_bamboo_staircase.py` — Pure standard-library exact integer verifier (8 checks, negative and mutation controls).
- `verify_bamboo_staircase.c` — C99 port of `verify_bamboo_staircase.py` (cross-language reproduction, byte-identical stdout).
- `BambooGreedySlingshot.lean` — Pure `Init` Lean 4.35 formalization (16 theorems, standard axioms only: $n \le 3$ optimality, `inst18`/`inst23` kernel checks, algebraic identities, and rational digit brackets; `k5`/`k6` are verified by exact integer simulation only).
- `cycle_attack.c`, `small_n_exhaustive.c` — Auxiliary C99 exact search tools.
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Version history (1.0.0 to 1.1.1).
- `RUN_RECORD.md` — Recorded commands, digests, and exit codes.
- `SHA256SUMS.txt` — SHA-256 checksums for all other files in this directory.

## Reproduction Commands

```bash
sha256sum -c SHA256SUMS.txt

# 1. Verifier of record (25/25 checks + strict CLI arg guard)
python3 -I -S -B -W error check_staircase_independent.py
python3 -O -I -S -B -W error check_staircase_independent.py
python3 -I -S -B -W error check_staircase_independent.py --bogus    # exit 2

# 2. Paired Python and C99 verifier (8/8 checks + negative/mutation controls)
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic verify_bamboo_staircase.c -o verify_bamboo_staircase
./verify_bamboo_staircase > out_c.txt
python3 -I -S -B -W error verify_bamboo_staircase.py > out_py.txt
python3 -O -I -S -B -W error verify_bamboo_staircase.py > out_pyO.txt
cmp out_c.txt out_py.txt && cmp out_py.txt out_pyO.txt
python3 -I -S -B -W error verify_bamboo_staircase.py --negative 1   # exit 1
python3 -I -S -B -W error verify_bamboo_staircase.py --mutate 1     # exit 1
python3 -I -S -B -W error verify_bamboo_staircase.py --bogus        # exit 2
```

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25622564

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650808
