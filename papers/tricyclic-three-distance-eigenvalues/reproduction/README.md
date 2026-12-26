# Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues

**Author:** Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.0  
**Web:** https://transoperability.com | https://transoperability.org

## Overview

This reproduction archive accompanies the manuscript *Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues*, which resolves Problem 5.1 of Hayat and Khan (`arXiv:2612.32925v1`, Section 5, p. 14): the complete bipartite graph $K_{2,4}$ is the unique connected tricyclic graph ($c = m - n + 1 = 3$) with exactly three distinct distance eigenvalues.

The proof combines:
1. A path-length bound for internal degree-$2$ paths ($L \le 4$ or $L + d_{\mathrm{out}} \le 9$) yielding $|V(G)| \le 23c - 21$ for fixed cyclomatic number $c \ge 2$ (specifically $|V(G)| \le 48$ at $c = 3$).
2. Exhaustive exact-integer verification over all $15$ connected tricyclic homeomorphic skeletons ($8$ surviving skeletons after excluding $7$ with $\ge 2$ loops via Lemma 3.6 of Hayat and Khan, testing $153{,}703$ graphs in the paired C/Python search and $142{,}127$ symmetry-reduced graphs plus $179{,}164$ unconditional graphs in the independent checker).
3. Exact minimal-polynomial verification for $K_{2,4}$ and equitable-partition obstruction proofs for $K_{2,k} + u_1 u_2$ and $K_{2,k} + \text{leaf}$ ($k \ge 3$).
4. Supporting Lean 4 arithmetic and algebraic lemmas (pure `Init`, no Mathlib, no `sorry`).

## Archive Contents

- `Jung_2026_tricyclic-three-distance-eigenvalues.pdf` — Compiled manuscript (8 pages).
- `main.tex` — LaTeX source of the manuscript.
- `fig_tricyclic_search.pdf` — Search-space figure included in `main.tex`.
- `raw/make_fig_tricyclic.py` — Script that regenerates `fig_tricyclic_search.pdf`.
- `tricyclic_distance_search.c` — C99 exhaustive exact-integer verifier.
- `tricyclic_distance_search.py` — Pure standard-library Python exact-integer verifier (byte-identical stdout to the C99 binary).
- `check_independent_tricyclic_distance.py` — Independent symmetry-reduced (Part B) and unconditional (Part C) verifier plus random path-bound stress test (Part A).
- `TricyclicDistance.lean` — Lean 4 supporting arithmetic/algebraic lemmas.
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Recorded commands, outputs, exit codes, and digests.
- `SHA256SUMS.txt` — SHA-256 checksums for all files in this directory.

## Reproduction Commands

Verify checksums first:

```bash
sha256sum -c SHA256SUMS.txt
```

### 1. Paired C99 and Python Exact-Integer Search

```bash
gcc -O2 -Wall -Wextra -Werror tricyclic_distance_search.c -o tricyclic_distance_search
./tricyclic_distance_search > out_c.txt
python3 -I -S -B -W error tricyclic_distance_search.py > out_py.txt
python3 -O -I -S -B -W error tricyclic_distance_search.py > out_py_O.txt
cmp out_c.txt out_py.txt && cmp out_py.txt out_py_O.txt
sha256sum out_c.txt out_py.txt out_py_O.txt
```

Negative controls (all exit with status `1`) and invalid CLI flag check (exits with status `2`):

```bash
./tricyclic_distance_search --negative 1
./tricyclic_distance_search --negative 2
./tricyclic_distance_search --negative 3
./tricyclic_distance_search --bogus
python3 -I -S -B -W error tricyclic_distance_search.py --negative 1
python3 -I -S -B -W error tricyclic_distance_search.py --bogus
```

### 2. Independent Symmetry-Reduced and Unconditional Checker

Fast mode (~5 s):

```bash
python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick
python3 -O -I -S -B -W error check_independent_tricyclic_distance.py --quick
```

Full mode (~60 s; checks 953 random paths, 142,127 symmetry-reduced graphs, and 179,164 unconditional graphs):

```bash
python3 -I -S -B -W error check_independent_tricyclic_distance.py
```

Mutation controls (exit `1`) and invalid CLI flag check (exit `2`):

```bash
python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 1
python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 4
python3 -I -S -B -W error check_independent_tricyclic_distance.py --bogus
```

### 3. Rebuild Figure and Manuscript

```bash
python3 raw/make_fig_tricyclic.py
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622521
