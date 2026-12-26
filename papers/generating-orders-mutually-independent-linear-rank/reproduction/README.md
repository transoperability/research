# Generating Orders and Mutually Independent Linear Rank Inequalities

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.2  
**Previous version (v1.0.1):** https://doi.org/10.5281/zenodo.25616413

## Contents

- `main.pdf` — Compiled A4 manuscript.
- `main.tex` — Complete LaTeX source including Appendix A witness tables.
- `CITATION.cff` — Citation metadata (previous version DOI `10.5281/zenodo.25616413`).
- `CHANGELOG.md` — Version history.
- `code/verify_generating_orders.py` — Exact pure-integer Python 3 verifier for the generating-order censuses (3/21/327), Fano and MK4 atomic checks, and negative controls (`python3 -I -B code/verify_generating_orders.py`, prints `ALL PASS`).
- `code/verify_generating_orders.c` — Float-free ISO C99 verifier for the exhaustive 64,016,001 subset-Ingleton checks (`psi^(1)`, `psi^(2)`) and 2,205,225 size-<=2 subset-Ingleton checks (`W_1`, `W_2`).
- `code/verify_matroid_separation.py` and `code/verify_matroid_separation.c` — Exact Python 3 and ISO C99 checks for the matroid separation section (six-term decompositions, 226-matroid rank-3 BFS, and full-subset Helgason–Lovász free-expansion matroids `M_1`, `M_2`).
- `SHA256SUMS` — SHA-256 checksums for all package files.

Note: The four continuous-LP optima (`-2/13`, `-1/5`, `-1/4`, `-7/22`) and the free expansions of `W_1`, `W_2` (sizes 22 and 16) are not reproduced directly by the shipped Python or C99 scripts.

## Scope

Addresses Open Problem 4 (Section 8, p. 47) of Bérczi, Gehér, Imolay, Lovász, Padró, and Schwarcz (`arXiv:2507.10709v2`) within explicitly enumerated generating-order classes for Theorems 7.1, 7.5, and 7.9, plus a section on separation by genuine 0/1 matroids (singleton six-term decompositions and Helgason–Lovász free-expansion matroids `M_1`, `M_2`). Unrestricted generating orders and Open Problem 1 of `arXiv:2507.10709v2` remain open.

Previous version (v1.0.1) archive: https://doi.org/10.5281/zenodo.25616413

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650249
