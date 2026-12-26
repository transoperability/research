# Universal Width-p L-Shaped Apery Sets and the Resonance Defect Theorem

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source (4 pages, US Letter)
- `paper/main.pdf`: Compiled manuscript PDF
- `verification/verify_self_w2_p01_oq54.py`: Pure-integer standard-library verifier (zero floating-point operations, zero divisions, zero modulo operators, zero assert statements)

## Verification
Run the verifier in normal and optimized Python modes:
- `python3 -I -B verification/verify_self_w2_p01_oq54.py`
- `python3 -I -B -O verification/verify_self_w2_p01_oq54.py`
- `python3 -I -B verification/verify_self_w2_p01_oq54.py --negative` (expected exit code 1)

## Version & Revision Note
- **Version 1.0.1 (December 21, 2026)**: Updated following post-release review. In Theorem 2(3), its proof, and the Abstract, separated the proved lower bound $\Delta_h(c_1, c_2) \ge (q(p-3)+2c_2)x$ (and complete eviction of $R_B$ for all $p \ge 4$) from equality, which is verified computationally for $p \in \{3,4,5,6\}$, $m \in \{1,2,3\}$ and explicitly marked as open for general $(p,d)$ (Open Question 1). Added the sign clarification $\phi(c_1, c_2) \equiv -w(c_1, c_2) \pmod{x}$ in Theorem 1(1).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25492118
