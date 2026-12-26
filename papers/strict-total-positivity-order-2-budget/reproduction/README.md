# Strict Total Positivity of Order 2 and Budget Monotonicity of the Normalized Defect Function

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Website: https://www.transoperability.com/ · https://www.transoperability.org/  
Date: 2026-12-20

## Contents

- `main.tex`: LaTeX source for the 3-page A4 note proving strict total positivity of order 2 (STP2) of the normalized defect kernel `g_a(d)`, strict budget monotonicity of `g_a(s)/g_a(k)` for all `k > s >= 2`, dual asymptotic decay in `a_hat`, and the closed form `g_a(2)/g_a(3) = 4/(a+4)`.
- `main.pdf`: Compiled PDF (`pdflatex`, 3 passes).
- `verify_h104.py`: Standalone pure-integer/rational Python verifier (zero floating-point arithmetic, zero `assert` statements; dual-mode deterministic under `python3 -I -S -B` and `python3 -I -B -O`).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 digests of the packaged files.

## Reproduction

```bash
python3 -I -S -B verify_h104.py
python3 -I -B -O verify_h104.py
```

Expected output (byte-identical in both modes):

```text
DET_32_32=1/2
RATIO_23_A2=2/3
RATIO_23_A5=4/9
RATIO_23_A10=2/7
ASYMP_C24=18
SCALED_24_A50=3750/239
STP2_CHECKS=217
STATUS=PASS_ALL
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25435404
