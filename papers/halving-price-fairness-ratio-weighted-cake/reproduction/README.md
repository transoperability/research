# Halving the Price-of-Fairness Ratio in Weighted Cake Cutting

Version: 1.0.2 (January 1, 2027)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, www.transoperability.com)
Pages: 8 (A4)
Keywords: cake cutting, price of fairness, entitlements, algorithmic game theory, B2AGI, Transoperability, Theory of Transoperability, ToT

Five self-contained theorems sharpening the price-of-fairness bounds, equality criterion, and computational complexity of weighted cake cutting (`arXiv:2612.44728v1`, to appear in AAMAS 2027).

## Contents
- `weighted-cake-cutting-pof-1.0.2.pdf`: Compiled A4 manuscript (8 pages; exact count checked with `pdfinfo`).
- `paper.tex`: LaTeX source (`\usepackage[T1]{fontenc}`).
- `verify_weighted_cake_pof.py`: Standalone pure-integer Python 3 verifier (uses only `sys`, no arguments).
- `verify_weighted_cake_pof.c`: Companion strict ISO C99 verifier.
- `WeightedCakePof.lean`: Companion pure-`Init` Lean 4 formalization (26 theorems; not re-compiled in the current environment).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
Run from the top directory of this package:
```
python3 -I -B verify_weighted_cake_pof.py
python3 -I -B -O verify_weighted_cake_pof.py
```
Both modes produce byte-identical stdout ending in `WEIGHTED_CAKE_POF_ALL_PASS` with exit status 0 and 0 bytes stderr. Negative controls `--negative 1` through `--negative 4` (and invalid `--negative 5`) each exit with status 1.

Companion C99 build and check:
```
gcc -std=c99 -O2 -Wall -Wextra -Werror verify_weighted_cake_pof.c -o verify_c99
./verify_c99
```
Produces byte-identical stdout to the Python verifier (exit status 0, 0 bytes stderr).

Concept archive (prior release lineage): https://doi.org/10.5281/zenodo.25832800

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25850281

## Final deposited PDF

The deposited file weighted-cake-cutting-pof-1.0.2.pdf was typeset again with its version DOI on page 1: 169866 bytes, SHA-256 ea1892f7acf451518c740200d2a54108430326a28435cfdf3acca6cff2bdd5ee. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
