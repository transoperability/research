# Simultaneous Multi-Level Minimum Repeats in Laminar Hierarchical Lockstep Fault Detours

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (December 21, 2026)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source
- `paper/main.pdf`: Compiled manuscript PDF
- `verification/verify_self_w2_p01_oq13.py`: Pure-integer standard-library verifier (16 instances verified against exhaustive lexicographic DP)

## Verification
Run the verifier in normal, optimized, and negative-control modes:
- `python3 -I -B verification/verify_self_w2_p01_oq13.py`
- `python3 -I -B -O verification/verify_self_w2_p01_oq13.py`
- `python3 -I -B verification/verify_self_w2_p01_oq13.py --negative` (expected exit code 1)

## Revision Note (Version 1.0.1)
Updated following post-release review:
- Replaced the worked example in Remark 1 (Necessity of the Refinement Hypothesis) with the verified crossing-partition counterexample P = 4, h = (2, 2, 3, 2), A = {{0,1},{2,3}}, B = {{0,2},{1,3}} (mu = 9, H_max = 5 for both, bounds (0,0), Pareto-minimal pairs (0,1) and (1,0)).
- Tightened Corollary 1 wording to "there exists an optimal schedule for the outermost level".
- Corrected the DP instance count in Section 3 from 13 to 16 (matching `dp_ok=True` across all 16 verifier instances).
- Updated date/version header to December 21, 2026 | Version 1.0.1 and normalized the archive layout to 1 PDF and 1 SHA256SUMS.txt.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25495806
