# A Sharp Measure-Zero-to-Open-Region Phase Transition at Block Size Three for Multiblock Boundary Lorentzian Matrices and Irrational-Ratio Realizations

Version: 1.0.1 (Previous version: https://doi.org/10.5281/zenodo.25404682)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `p1ge3-open-realizability-phase-transition_1.0.1.pdf`: Compiled manuscript (A4, pdfTeX, 6 pages).
- `p1ge3-open-realizability-phase-transition.tex`: Complete LaTeX source.
- `verify_p1ge3_phase_transition.py`: Pure standard-library exact rational and Q(sqrt(2)) verification script (unchanged from Version 1.0.0).
- `RUN_RECORD.txt`: Exact build provenance and dual-mode verification transcript.
- `SHA256SUMS.txt`: SHA-256 checksums for all package files.
- `CITATION.cff`: Citation metadata.
- `LICENSE`: License text.

## Changes from Version 1.0.0

Following post-release review, Version 1.0.1 applies two mathematical scope corrections and two minor clarifications (leaving Theorems 1 and 2, Lemma 1, Table 1, and the verifier script otherwise unchanged):

1. Scoped Corollary 1 to the three tuples (4,2,2), (5,3,2), and (10,2,3,5) certified at all corners of [19/20, 99/100]^(m-1), documented the explicit counterexample m=13, p_2=...=p_13=2, eta=(19/20,...,19/20) where u_k = -20/361 < 0, and clarified that delta = delta(m, p) > 0 in Theorem 1(3) depends on the block parameters.
2. Scoped the Abstract and Introduction to state that the rationality obstruction disappears for the two proved p_1 >= 3 families (p_1 = sum_(k>=2) p_k >= 4 and (3,3,3)), noting that the transition is already visible at p_1 = 3 while general p_1 >= 3 cases such as (3,2,2) remain open.
3. Softened "necessarily" to "presumably" in Section 6, Open Question 1.

## Verification

Run the verifier in isolated dual-mode and negative-control mode:

```bash
python3 -I -S -B verify_p1ge3_phase_transition.py
python3 -I -S -B -O verify_p1ge3_phase_transition.py
python3 -I -S -B verify_p1ge3_phase_transition.py --negative
sha256sum -c SHA256SUMS.txt
```

Previous version: https://doi.org/10.5281/zenodo.25404682

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25496941
