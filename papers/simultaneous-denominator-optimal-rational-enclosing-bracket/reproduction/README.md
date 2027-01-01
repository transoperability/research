# Simultaneous Denominator-Optimal Rational Enclosing Bracket Pairs and Semiconvergent Characterization for Mean-MAD-Variance Third-Moment Envelopes (v1.0.1)

Author: Henry Chan Jung  
Affiliation: B2AGI · TRANSOPERABILITY  
ORCID: 0009-0007-6512-3326  
Website: www.transoperability.com  
Version: 1.0.1 (January 2, 2027)

## Contents
- `paper.tex` — LaTeX source (2-page A4 manuscript)
- `25417304_1.0.1.pdf` — Deterministically compiled PDF
- `fig1_optimal_pairs.pdf` — Vector comparison figure
- `verify_mmv_optimal_pairs.py` — Pure-integer / `fractions.Fraction` dual-mode verifier (14/14 checks, fail-closed CLI, optional `--brute`, `--negative` control)
- `out_norm.txt`, `out_opt.txt` — Byte-identical normal and `-O` verification outputs
- `CHANGELOG.md` — Changes from v1.0.0 to v1.0.1
- `CITATION.cff` — Citation metadata
- `RUN_RECORD.txt` — Build and verification record
- `SHA256SUMS` — SHA-256 manifest for package files

## Verification
```bash
python3 -I -B -W error verify_mmv_optimal_pairs.py
python3 -I -B -O verify_mmv_optimal_pairs.py
python3 -I -B -W error verify_mmv_optimal_pairs.py --negative
```
Normal and `-O` runs exit `0` with `SUMMARY PASSED=14 FAILED=0` and byte-identical stdout. The `--negative` control and unknown/extra CLI flags exit `2`.

## What changed in v1.0.1
Updated following post-release review of v1.0.0: replaced the uniqueness step in Theorem 1 with the Farey gap argument, derived `v_e`, `s_e`, and the radical-free membership test for `U`, made the definitions of `[ell^{CF}, u^{CF}]` and `k_{grid}^*` explicit in Theorem 2(3), added the termination argument for accelerated Stern-Brocot search in Theorem 1(2), added Corollary 3 (closed-form interval-length denominator bounds), added classical citations (Khinchin 1964; Hardy and Wright 2008), conditioned the abstract's partial-quotient statement, stated the `3 x 5 x 39 = 585` sweep grid explicitly, updated the Figure 1 caption, and hardened the verifier CLI with `--brute` and fail-closed argument parsing.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25877742
