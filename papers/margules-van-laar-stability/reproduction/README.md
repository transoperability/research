# Algebraic Biazeotropy, Critical Loci, and Phase-Stability Separation in Three-Suffix Margules and Van Laar Binary Mixtures (1.0.0)

- **Author**: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation**: B2AGI · TRANSOPERABILITY
- **Web**: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `Jung_2026_margules-van-laar-biazeotropy-stability-1.0.0.pdf` — Compiled manuscript
- `margules_van_laar_biazeotropy_stability.tex` — LaTeX source
- `fig1_margules_van_laar_stability_and_biazeotropy.pdf` — Figure 1 (Margules vs. Van Laar concavity, biazeotropy, and c-scaling stability separation)
- `verification/verify_margules_van_laar_biazeotropy.py` — Pure-rational 8-gate Python verifier (`fractions.Fraction` only; zero third-party dependencies)
- `verification/make_fig1.py` — Matplotlib script for Figure 1
- `SHA256SUMS` — File integrity manifest

## Reproducing Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_margules_van_laar_biazeotropy.py
python3 -I -B -O verification/verify_margules_van_laar_biazeotropy.py
```
Expected output for both modes:
`SUMMARY 8 8`
`ALL GATES PASSED: 8/8 (source checks passed)`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141080
