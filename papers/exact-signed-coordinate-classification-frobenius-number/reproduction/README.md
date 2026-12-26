# Exact Signed-Coordinate Classification, Frobenius Number, and Resonance Optimality for <x, g1, g2, x+1>

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (December 21, 2026)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source (4 pages, US Letter)
- `paper/main.pdf`: Compiled manuscript PDF
- `verification/verify_self_w2_p01_oq55.py`: Pure-integer standard-library verifier (zero floating-point operations, zero divisions, zero modulo operators, zero assert statements)

## Verification
Run the verifier in normal and optimized Python modes:
- `python3 -I -B verification/verify_self_w2_p01_oq55.py`
- `python3 -I -B -O verification/verify_self_w2_p01_oq55.py`
- `python3 -I -B verification/verify_self_w2_p01_oq55.py --negative` (expected exit code 1)

## Revision Note (Version 1.0.1)
Updated following post-release review: corrected the odd-$d$ leading-coefficient bound for corner $A$ in the proof of Corollary 1 ($\lfloor(d+p)/2\rfloor \le p - 2 + (d-1)/2$, strictly beaten for all $p \ge 4$, with the direct $p=4$ check $W(B)-W(A)=d>0$ retained), added the $-x < u - c_1 d < x$ justification for leading-coefficient comparisons on $T_S$, and refined the wording of the second inequality in the Abstract.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489888
