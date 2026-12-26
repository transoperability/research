# The Universal mod-$2w$ Congruence Dichotomy for Canonical Trace Colength in $\langle x-d, x-w, \dots, x+w \rangle$

## Author
Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID: `0009-0007-6512-3326`  
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source for the 4-page US Letter manuscript.
- `paper/main.pdf`: Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq67.py`: Pure-integer standard-library verifier auditing eight gates across neighborhood radii $w \in \{1, 2, 3, 4\}$, period halving for even $d$ at $w = 2$, and the exact triangle and generator-count laws for $w = 2$, $d \equiv 0 \pmod{4}$.

## Verification
Run the verifier in standard mode, optimized mode, and negative-control mode:

```bash
python3 -I -B verification/verify_self_w2_p01_oq67.py
python3 -I -B -O verification/verify_self_w2_p01_oq67.py
python3 -I -B verification/verify_self_w2_p01_oq67.py --negative
```

Expected results:
- Standard and optimized modes exit `0` with identical stdout (`8/8 PASS`).
- Negative-control mode (`--negative`) exits `1` (`0/8 PASS`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467836
