# Counting Local-Complementation Orbits Around Prime Leaves of Strong Split Trees

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
Affiliation: B2AGI / TRANSOPERABILITY  
Version: 1.0.0 (December 2026)

## Contents

- `Jung_2026_prime-leaf-lc-orbits_1.0.0.pdf` — Compiled 7-page A4 manuscript (`pdflatex`, clean log).
- `paper/main.tex` — LaTeX source for the manuscript.
- `paper/fig1_prime_leaf_orbits.pdf` — Vector graphic for Figure 1.
- `src/check_independent_lcprime.py` — Independent from-scratch pure-Python verifier for all 16 prime-leaf strong split tree configurations (up to n = 14, 772,464 graphs), prime-free junction invariance, unlabeled distance-hereditary LC-orbit counts (n = 3..10), labeled orbits and root-invariant DP minima (n = 3..8), and star-junction closed forms (d = 3..6), with negative controls `--mutate 1..6`.
- `src/check_independent_lcprime.out` — Reference output matching dual-mode execution of `check_independent_lcprime.py`.
- `src/verify_dh_orbits.py` and `src/verify_dh_orbits.c` — Pure-integer 60-check verification suites covering colored strong split tree enumeration (n = 3..11), O(n^2) minimum-edge tree DP vs. brute force, root-invariance up to n = 40, normal-form pinning gap, and the C_5-junction 3,960-graph partition, with negative controls `--negative 1..3`.
- `src/dh_orbits_aux.lean` — Auxiliary Lean 4 file proving 16 finite/algebraic helper lemmas (does not formalize graphs or LC orbits and was not locally compiled in this build environment).
- `RUN_RECORD.txt` — Exact build and verification record matching the deposited PDF.
- `CITATION.cff` — Citation metadata (Citing File Format 1.2.0).
- `SHA256SUMS` — SHA-256 checksums for all files in this archive.

## Reproduction

```bash
# 1. Verify C and Python 60-check suites (identical stdout, FNV1A_64=61d5b7bff2dae69f)
gcc -std=c99 -O2 -Wall -Wextra -Werror src/verify_dh_orbits.c -o verify_dh_orbits_c
./verify_dh_orbits_c > c.out
python3 -I -B src/verify_dh_orbits.py > py1.out
python3 -I -B -O src/verify_dh_orbits.py > py2.out
cmp c.out py1.out && cmp py1.out py2.out

# Negative controls (all exit 1)
for k in 1 2 3; do ./verify_dh_orbits_c --negative $k; done
for k in 1 2 3; do python3 -I -B src/verify_dh_orbits.py --negative $k; done

# 2. Independent from-scratch prime-leaf LC-orbit verifier (~95 s per mode)
python3 -I -B src/check_independent_lcprime.py > lc1.out
python3 -I -B -O src/check_independent_lcprime.py > lc2.out
cmp lc1.out src/check_independent_lcprime.out && cmp lc1.out lc2.out
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616542
