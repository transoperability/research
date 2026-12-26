# Exact Algebraic Structure of the Predicted Kagome Ashkin-Teller Equal-Distance Boundaries

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1  
**License:** CC-BY-4.0  
**Concept DOI:** https://doi.org/10.5281/zenodo.25580518  
**Previous version (v1.0.0):** https://doi.org/10.5281/zenodo.25580519

## Overview

This package contains the manuscript, figure, pure-rational Python verifier, `sympy` cross-check, and pure-`Init` Lean 4.35 integer-cleared certificates for the exact algebraic closure of the predicted equal-distance phase boundaries (Eq. (18)) of the isotropic kagome Ashkin-Teller model in Peng, Yin, Hung, Jin, and Ji (`arXiv:2612.07099v1`, 2026).

The categorical equal-distance boundary is itself an approximation (the corresponding Wu polynomial deviates from numerical estimates at order 10^-4 to 10^-5; Jacobsen–Scullard 2012). All results here certify the exact algebra of those predicted equations rather than claiming an exact physical critical point.

## Contents

- `main.tex` — LaTeX manuscript source.
- `main.pdf` — Compiled PDF manuscript.
- `figures/kagome_at_phase_boundary.pdf` — Phase-boundary and triple-point zoom figure.
- `src/verify_kagome_at.py` — Pure-stdlib rational verifier (52/52 checks, dual-mode `-I -B` and `-I -B -O`, 4 mutation kills, 1 negative control).
- `src/KagomeAT.lean` — Dependency-free Lean 4.35 integer-cleared certificates (`KagomeAT`).
- `src/tp16.py` — Compact `sympy` cross-check of concurrency ratio and root locations.
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 checksums for all files in this package.

## Reproduction

```bash
python3 -I -B src/verify_kagome_at.py
python3 -I -B -O src/verify_kagome_at.py
python3 -I -B src/verify_kagome_at.py --negative
python3 -I -B src/tp16.py
pdflatex main.tex && pdflatex main.tex
```

Post-release review update (1.0.1): fixed the honeycomb ordering integer certificate (`1875 < 3481` replacing `3*125^2 < 691^2`) in `main.tex`, `src/KagomeAT.lean`, and `src/verify_kagome_at.py` (G7); corrected Table 1 honeycomb slopes from normalized `R` to `dK/dJ = tau * R` (`tau = sqrt(9 - 5*sqrt(3))`); scoped Lean coverage accurately and fixed the `thm4` comment sign; added one-prime irreducibility certificates (`mod 29` for `M_12`, `mod 13` with `sqrt(3) -> 4` for `P_norm`); added `x_P4` and triangular/honeycomb branch definitions, `(J_tp, K_tp)` brackets, physical-root exclusion note, and Jacobsen–Scullard (2012) reference; aligned Page 1 URLs, Concept DOI, PDF keywords, `CITATION.cff`, and `README.md`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614989
