# Rational Level-Set Roots and Threshold Inversion for the 1:1 Haldane Rate Law

**Author:** Henry Chan Jung (ORCID: `0009-0007-6512-3326`)  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Version:** `1.0.0` (2026-12-13)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `Jung_2026_haldane-rational-levelset-roots-inversion-1.0.0.pdf` — Compiled manuscript (PDF).
- `haldane_rational_levelset_roots_inversion.tex` — LaTeX source.
- `fig1_haldane_levelset_roots_and_threshold.pdf` — Publication Figure 1 (vector PDF).
- `verification/verify_haldane_levelset_roots.py` — Exact rational verification script (`fractions.Fraction`, 8 verification gates, 4,096 rational pairs).
- `verification/make_fig1.py` — Reproduces `fig1_haldane_levelset_roots_and_threshold.pdf`.
- `supplementary/auxiliary_kinetics_identities.md` — Auxiliary enzyme kinetics identities (mixed-inhibition $\mathrm{IC}_{50}$, reversible Haldane flux ceiling, Briggs–Haldane conservation law).
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_haldane_levelset_roots.py
python3 -I -B -O verification/verify_haldane_levelset_roots.py
python3 verification/make_fig1.py
pdflatex -interaction=nonstopmode haldane_rational_levelset_roots_inversion.tex
pdflatex -interaction=nonstopmode haldane_rational_levelset_roots_inversion.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141107
