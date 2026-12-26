# Canonical Trace Colength and Uniformly Bounded Minimal Generators for $\langle x, x-d, x-1, x+1 \rangle$

## Author
Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID: `0009-0007-6512-3326`  
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source for the 4-page US Letter manuscript.
- `paper/main.pdf`: Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq65.py`: Pure-integer standard-library verifier checking eight gates across periods $q = 1, 2$ for $d \in \{2, \dots, 11\}$ and period $q = 3$ for $d \in \{2, \dots, 8\}$.

## Verification
Run the verifier in standard mode, optimized mode, and negative-control mode:

```bash
python3 -I -B verification/verify_self_w2_p01_oq65.py
python3 -I -B -O verification/verify_self_w2_p01_oq65.py
python3 -I -B verification/verify_self_w2_p01_oq65.py --negative
```

Expected results:
- Standard and optimized modes exit `0` with identical stdout (`8/8 PASS`).
- Negative-control mode (`--negative`) exits `1` (`0/8 PASS`).

## Version & Revision Note
- **Version 1.0.1 (December 21, 2026)**: Updated following post-release review. In the Abstract parity dichotomy sentence, restricted the reflection symmetry $r \leftrightarrow d + 1 - r$ ($1 \le r \le d$) to odd $d \ge 3$ and stated explicitly the $d = 2$ values $1, 0, 1$ for $r = 0, 1, 2$ (matching Theorem 1 and Table 1).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25492276
