# Mod-1594323 Quartic Perturbation Law, Identical Excess-5 Quartic Cancellation, and the Seven-Level Excess-5 Valuation Cascade

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Website:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.3 (24 December 2026; builds on v1.0.2, Zenodo DOI 10.5281/zenodo.25552897)
- **Primary source:** E. Suleymanov, *Generic Identification of Finite Luce Mixtures from Menu Variation*, arXiv:2612.24954v1 (2026), https://arxiv.org/abs/2612.24954v1

## Contents
- `paper/main.tex`: LaTeX source (A4, 4 pages).
- `paper/fig_mod1594323_quartic.pdf`: Vector figure showing the mod-$3^{13}$ splitting.
- `paper/main.pdf`: Compiled PDF.
- `verification/verify_mod1594323_quartic.py`: Read-only standard-library exact verifier (`fractions`, `sys`).
- `SHA256SUMS`: Package file SHA-256 digests.

## Reproducing Verification
```bash
python3 -I -B verification/verify_mod1594323_quartic.py
python3 -I -B -O verification/verify_mod1594323_quartic.py
```
Expected result: `56/56 PASS` in ~0.142 s, `DIFF=0`, stdout SHA-256 `5f57e5aa3080cb9324cd868cd445b88498533a5b416dccab6a534d54ee98df76`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552897

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25603458
