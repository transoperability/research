# Smoluchowski Coagulation Kinetics: Unified Peak-Deficit Identity, Constant-Numerator 3/2 Law, and Bilinear Riccati Bounds

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
Affiliation: B2AGI · TRANSOPERABILITY  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `Jung_2026_smoluchowski-coagulation-peak-ceilings-polydispersity-1.0.0.pdf`: Compiled manuscript.
- `Jung_2026_smoluchowski-coagulation-peak-ceilings-polydispersity-1.0.0.tex`: LaTeX source.
- `verification/verify_smoluchowski_coagulation_bounds.py`: Pure-rational 8-gate regression suite (1,056 unified integral deficit cases + 54,000 truncated-weight monotonicity checks + finite instances of Theorems 1, 3, 4, and 5 + invalid-domain checks + AST audit).
- `figures/make_fig1.py`, `figures/fig1_smoluchowski_coagulation.pdf`, `figures/fig1_smoluchowski_coagulation.png`: Figure 1 generator and outputs.
- `SHA256SUMS`: SHA-256 manifest for all archive files.

## Reproduction Commands

Run from the unpacked archive root (Python 3.9+):

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_smoluchowski_coagulation_bounds.py
python3 -I -B -O verification/verify_smoluchowski_coagulation_bounds.py
```

Expected output for both Python modes:

```text
SUMMARY 8 8 | unified_cases=1056 | delta_cases=54000 | ALL GATES PASSED: 8/8 (source checks passed)
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141124
