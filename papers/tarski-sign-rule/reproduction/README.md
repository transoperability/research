# Lower Bounds, Generalized Step Sizes, and Exact Small Minimax Values for Sign Rules in Tarski Fixed-Point Algorithms (v1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Status: Preprint (Version 1.0.1)

## Overview
- Target problem: Chen, Gao, Li, and Yannakakis, *Tarski Fixed Points in Quasipolynomial Time*, arXiv:2612.38252v1 (23 December 2026), placed against Chen, Gao, Li, Rubinstein, and Yannakakis, *Tarski Fixed Points in Quasi-FPT Queries*, arXiv:2610.07055v1 (5 October 2026).
- v1.0.1 revision fixes: added explicit $(n,T)$-sign-rule, failure, and $E^*(n,T)$ definitions; added 1-line induction proof of `N(d,h) + 1 <= 2^{dh+1}`; added required hypothesis `2^{d-1} < 2k` in Theorem 1(3) and corrected reversed proof inequality; restricted Lemma 2(2) to `eps in (0, 1)` (`q = ceil(8/eps) >= 9`) and scoped it as an arithmetic inequality; corrected both arXiv bibliography entries (`CGLY26`, `CGL26`); relabeled the analysis-template remark as a heuristic (not proved here); enforced strict CLI validation (exit code `2`) across all three executable verifiers; replaced the `F1` tautology with a real DP minimax tie-break comparison on `(2,1), (3,1), (3,2)`.

## Package Contents
- `paper/main.pdf`, `paper/main.tex` — short research note (Version 1.0.1).
- `verification/verify_tarski_sign_rule.py` — 60 exact checks (FNV1A_64 = `6d6200678b1278e5`; accepts only no args or `--negative {1,2,3}`, exits `2` otherwise).
- `verification/verify_tarski_sign_rule.c` — exact C counterpart (`gcc -O2 -Wall -Wextra`; byte-identical output to Python; strict CLI exit `2`).
- `verification/verify_tarski_sign_rule.py.out`, `verification/verify_tarski_sign_rule.c.out` — live outputs.
- `verification/check_independent_tarski.py`, `verification/check_independent_tarski.out` — 37/37 checks including exact minimax table and DP `F1` tie-rule invariance check (accepts only no args or `--mutate {1..5}`, exits `2` otherwise).
- `lean/TarskiSignRuleBarrier.lean`, `lean/TarskiSignRuleBarrier.lean.out` — arithmetic helpers only (Pure Init Lean 4; Lean compiler not installed in this build environment, `.out` carried verbatim from source bundle).
- `SHA256SUMS` — SHA-256 digests of all files above.

## Reproducing Python and C Checks
```bash
python3 -I -B verification/verify_tarski_sign_rule.py
gcc -O2 -Wall -Wextra verification/verify_tarski_sign_rule.c -o /tmp/verify_tarski && /tmp/verify_tarski
python3 -I -B verification/check_independent_tarski.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25652303
