# An Omega(n / eps^{2/3}) Lower Bound for Distributed Estimation of Set-Disjointness (v1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Status: Preprint (Version 1.0.0)

## Overview
- Target problem: Gopalan, Meka, Raghavendra, Singhal, and Wigderson, *The communication complexity of distributed estimation*, arXiv:2511.21015v2 (FOCS 2026), Section 1.4 bullet 1 (PDF p. 11 / printed p. 9).
- Headline result (Theorem 1): `R_bar_eps(DISJ_n) = Omega(n / eps^{2/3})` for `eps in [(1/250) * 2^{-3 floor(n/4)/2}, 1/250]`, conditional on Theorem 1.3 and Theorem 6.2 of Sawettamalya and Yu (arXiv:2607.07396v1, unrefereed preprint) under the inherited promise-input correctness notion over `mu^t`.
- Companion remarks: folklore discrepancy `1/(2n+1)` (not globally tight; `n=2` min is `2/9 > 1/5`), general `g` (bullet 2), weighted EQ-sum extending Corollary 3.3 (not claimed strictly optimal), and `SINK_m o XOR` partial remark (bullet 4, crediting Chattopadhyay–Mande–Sherif).

## Package Contents
- `paper/main.pdf`, `paper/main.tex` — 5-page manuscript.
- `verification/verify_distributed_estimation_finite_core.py` — 60 integer/rational finite checks (rows `S3_DOM_*` relabeled to `S3_CMP_*`).
- `verification/verify_distributed_estimation_finite_core.c` — exact C counterpart (compiled with `gcc -O2 -Wall -Wextra`; byte-identical output to Python, FNV-1a digest `77848640c29a47d2`).
- `verification/verify_finite_core_py.out`, `verification/verify_finite_core_c.out` — live outputs.
- `verification/check_independent_distributed_estimation.py`, `.out` — 18/18 independent checks with 5/5 mutations rejected (including `n=2` LP primal/dual = `2/9`).
- `lean/DistributedEstimationFiniteCore.lean`, `lean/lean_masked.out` — finite identities only (Lean 4.35.0; Lean binary not installed in this build environment, `lean_masked.out` carried verbatim from source bundle).
- `SHA256SUMS` — SHA-256 digests of all files above.

## Notes
- External citation credit for the multiplicative lower bound uses `[VGWWZ15]`.
- Reproducing Python and C checks:
  ```bash
  python3 verification/verify_distributed_estimation_finite_core.py
  python3 verification/check_independent_distributed_estimation.py
  ```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25595179
