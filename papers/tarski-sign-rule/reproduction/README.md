# Lower Bounds, Generalized Step Sizes, and Exact Small Minimax Values for Sign Rules in Tarski Fixed-Point Algorithms (v1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Status: Preprint (Version 1.0.0)

## Overview
- Target problem: Chen, Gao, Li, and Yannakakis, arXiv:2612.38252v1 (23 December 2026, 13 pp.), Section 1 open problem (PDF p. 2 / printed p. 1).
- Theorem 1: For n >= N(d,h) and T <= h^d, every deterministic (n, T)-sign rule fails at least ceil(T / 2^{d-1}) times, and a fixed oblivious distribution forces expected failures >= T / 2^d. Lemma 2's (log n)^{O(log k)} bound is optimal up to a factor 2 in the exponent for fixed k as n -> infinity.
- Theorem 2: For step size eta = 1/q in (0, 1/3), the exponent 2r drops from ~11.77 log2(2k) (fixed T at every level) to (2+eps) log2(2k) (constant factor); per-level T variants achieve 5.88 and (1+eps). At eta = 1 the bound is vacuous (base 2 > 1).
- Analysis-template remark: Under independent worst-case sequences with fixed T and ceil(log k) halvings, the proof template cannot beat (log n / log k)^{Omega(log^2 k)} (a limitation of the proof technique, not a bound on Tarski search).

## Package Contents
- `paper/main.pdf`, `paper/main.tex` — short research note.
- `verification/verify_tarski_sign_rule.py` — 60 exact checks (FNV1A_64 = `6d6200678b1278e5`).
- `verification/verify_tarski_sign_rule.c` — exact C counterpart (`gcc -O2 -Wall -Wextra`; byte-identical output to Python).
- `verification/verify_tarski_sign_rule.py.out`, `verification/verify_tarski_sign_rule.c.out` — live outputs.
- `verification/check_independent_tarski.py`, `verification/check_independent_tarski.out` — 37/37 checks including exact minimax table and `F1` tie-rule invariance check.
- `lean/TarskiSignRuleBarrier.lean`, `lean/TarskiSignRuleBarrier.lean.out` — arithmetic helpers only (Pure Init Lean 4; Lean compiler not installed in this build environment, `.out` carried verbatim from source bundle).
- `SHA256SUMS` — SHA-256 digests of all files above.

## Reproducing Python and C Checks
```bash
python3 verification/verify_tarski_sign_rule.py
python3 verification/check_independent_tarski.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25597557
