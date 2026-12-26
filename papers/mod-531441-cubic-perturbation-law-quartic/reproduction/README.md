# Mod-531441 Cubic Perturbation Law, Quartic Barrier Theorem, and the Six-Level Excess-5 Valuation Cascade

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (19 December 2026)
- **Primary source:** E. Suleymanov, *Generic Identification of Finite Luce Mixtures from Menu Variation*, arXiv:2612.24954v1 (2026), https://arxiv.org/abs/2612.24954v1

## Contents
- `paper/main.tex`: LaTeX source (A4, 3 pages).
- `paper/fig_mod531441_exc5.pdf`: Vector figure showing the 18 quadruply-vanishing blocks modulo $3^{12}=531441$.
- `paper/main.pdf`: Compiled PDF.
- `verification/verify_mod531441_exc5.py`: Read-only standard-library exact verifier (`fractions`, `sys`).
- `SHA256SUMS`: Package file SHA-256 digests.

## Reproducing Verification
```bash
python3 -I -B verification/verify_mod531441_exc5.py
python3 -I -B -O verification/verify_mod531441_exc5.py
```
Expected result: `48/48 PASS` in ~0.080 s, `DIFF=0`, stdout SHA-256 `cbb5ae4b23037ea8cf5e2d5813a722253936a8f87c2ae5a9edc8b4430d43e441`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25410906
