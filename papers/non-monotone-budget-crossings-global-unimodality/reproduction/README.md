# Non-Monotone Budget Crossings and Global Unimodality for Defect Ratios of $C_4$-Free Graph Blow-Ups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 20, 2026

## Contents

- `main.pdf`: 3-page A4 manuscript exhibiting connected $C_4$-free trees ($T_{3,4,5}$ on 12 vertices and $T_{2,7,8}$ on 13 vertices) with non-monotone defect ratios $D_{\mathrm{twin}}/D_{\mathrm{block}}$ and proving global unimodality via $\mathrm{STP}_\infty$ variation diminishing.
- `main.tex`: Complete LaTeX source.
- `verify_h106.py`: Standalone pure-stdlib exact rational verification script (`fractions.Fraction`, `math.comb`, zero `assert`, zero `float`).
- `SHA256SUMS`: Cryptographic checksums for all files in the package.
- `CITATION.cff`: Machine-readable citation metadata.

## Verification

Run:

```bash
python3 -I -S -B verify_h106.py
python3 -I -B -O verify_h106.py
```

Expected byte-identical output:

```text
TREE_278_N=13 R2=40/49 R3=17/21 R4=358/427 CROSSING_1=(6,7) TREE_345_N=12 ASYMP=1/14 CROSS_CHECKS=119 STATUS=PASS_ALL
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25437396
