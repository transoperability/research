# Mathematical Mapping — `POSTSELECTION_NESTING`

- **Card:** `target card`
- **Primary Paper:** S. Farhat & F. Didehvar, *"What Can Postselection on Halting Decide?"*, `arXiv:2611.20517v2` (2026-11-21), §6.1 Open Questions (`Sampled oracles`).
- **Pre-Computation Seal:** `PREDICTIONS_SEALED_20261127_ROUND24.md`

---

## Claim Registry

### C1 — Lean 4 Formalization of Cancellation, Alternating Partial Sums & Section 4 Margins
- **Status:** `FORMALIZED`
- **Artifact:** `proof_files/PostselectionNesting.lean` (pure `Init`, Lean 4.35.0, `0 sorryAx`)
- **Verified Theorems:** `exact_cancellation_cleared`, `exact_hit_numerator`, `two_mul_pow_lt`, `exact_parity_alternating_sum`, `budget_strictly_lt_one`, `n0_side_channel_threshold`, `side_channel_confidence_margin`, `strict_slack_positive_gap`, `strict_slack_halved_gap`.
- **Matches Paper Definitions:** Theorem 3.2 alternating branch weights, Theorem 4.7 $n(\rho, \eta)$ boundary (`\rho R^j \le 1`), §6.1 sampled oracle probabilities.

### C2 — Depth-$k$ $\Delta_{k+1}^0$ Upper Bound, Section 4 Side-Channel Override & One-Sided Finite-Support Cancellation
- **Status:** `SKETCHED` (not `PROVED`; the `(H0, C_{\eta_k})` reverse inclusion is open, and the sketches place the depth-two `(H0, C0)` class between $\bigcup_{n} \mathrm{tt}_n^{\mathbf{0}'}(\mathbf{0}'')$ and $\Delta_3^0$)
- **Artifact:** `proof_files/postselection_nesting_proof.md`
- **Key Results:**
  1. Depth-$k$ `(H0)` sampled-oracle stacks lie in $\Delta_{k+1}^0$.
  2. Any inner floor $\rho_j < 1$ carries a uniform-gap $\mathbf{0}^{(j)}$ side channel overriding $n(\rho_j, \eta_j) = 0$ and lifting depth-$k$ `(H_{\rho_k}, C_{\eta_k})` to $\mathrm{tt}_{n(\rho_k, \eta_k)}^{\mathbf{0}^{(k-1)}}(\mathbf{0}^{(k)})$ (sketched under strict slack $\rho_k R_k^{n_k} < 1$; the reverse inclusion under `(H0, C_{\eta_k})` is open), while `(H1)` collapses back to depth 1 via Prop 4.3.
  3. Zero-error parity-sign cancellation (`T_i = i + 10`) decides finite-support unbounded-change `PARITY(z)` under `(H0, C0)`.

### C3 — Exact-Rational Finite-Horizon Witnesses
- **Status:** `WITNESS_VERIFIED`
- **Artifacts:** `verification/verify_postselection_v1.py`, `witnesses/postselection_witnesses.json`
- **Scope:** Exact `fractions.Fraction` propagation over 11 finite-support bitstrings (`c = 0..8` hits with sparse zero gaps), 3 Section 4 $n=0$ side-channel parameterizations ($m \in \{5, 8, 10\}$), and 3 relativized Theorem 4.7 strict-slack tuples ($n \in \{1, 2, 3\}$).

STATUS: COMPLETE
