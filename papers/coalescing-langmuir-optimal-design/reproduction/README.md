# Coalescing Multi-Site Langmuir Isotherms: Residue Inverse Jacobians, Global E/A-Optimal Chebyshev Designs, and Pearson Chi-Square Rounding (1.0.1)

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
Affiliation: B2AGI · TRANSOPERABILITY  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, Langmuir isotherm, coalescing mixtures, E-optimality, A-optimality, Chebyshev nodes, Pearson chi-square rounding

## Contents

- `Jung_2026_coalescing-langmuir-optimal-design_1.0.1.pdf` — Compiled manuscript (revision correcting Theorem 5 $x_0$-scale application, Theorem 4 $P_0'$ convergence wording, Theorem 1 residue-at-infinity sign, and adding the fifteenth $x_0=2$ separation check)
- `Jung_2026_coalescing-langmuir-optimal-design_1.0.1.tex` — LaTeX source
- `verification/verify_coalescing_langmuir_optimal_design.py` — Pure Python 3.9+ exact rational (`fractions.Fraction`) 15-check verifier (0 floats, 0 `assert`, 0 `/`)
- `SHA256SUMS` — SHA-256 checksums for all archive files

## Reproduction

From the extracted archive root directory, run:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_coalescing_langmuir_optimal_design.py
python3 -I -B -O verification/verify_coalescing_langmuir_optimal_design.py
```

Both Python modes produce identical output: `SUMMARY 15 15`.

Baseline Zenodo record (v1.0.0): https://doi.org/10.5281/zenodo.25141046

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25161694
