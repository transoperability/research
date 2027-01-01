# Theorem-to-Lean & Verifier Mapping — Round 26 (`ALT_PRM_STABILITY`)

STATUS: COMPLETE

- Target paper: `arXiv:2611.02521v1` §8 (Eq. 30), §9.1 (Open question on `Alt-lambda PRM+` for $\lambda > 1/2$), Appendix B.1 (`K(q, a)`).
- Proof document: `proof_files/alt_prm_stability_proof.md`.
- Lean formalization: `proof_files/AltPrmStability.lean` (pure `Init`, Lean `4.35.0`, zero `sorry`, zero axioms).
- Independent verifier: `verification/verify_alt_prm_round26_v1.py` + `witnesses/alt_prm_stability_witnesses.json`.

| Claim / Section in Proof | Formalized / Verified Statement | Artifact Symbol / Check | Status |
|---|---|---|---|
| **C1 / Theorem 1** (Alternating Hopf Non-Crossing) | Cross-term unit-circle residual $2(K-d)(d v^2 + K u^2) > 0$ for all $l,d,v > 0$, $K = d + 2l$ | `AltPrmStability.alt_hopf_noncrossing` | FORMALIZED |
| **C1 / Theorem 2** (Critical $a_0 < 1$ Gap) | At $\mu = \mu_{\mathrm{crit}} = 4d^2/(d+2l)^2$, $a_0 = 4l^2/(d+2l)^2 < 1$ | `AltPrmStability.critical_a0_strictly_lt_one` | FORMALIZED |
| **C1 / Theorem 3a** (Jury $b_0 - b_2 > 0$) | For $\lambda = l/d > 0$, $\mu = p/q > 0$, cleared numerator $p l(2qd^3 + pl(d^2 + 2dl)) > 0$ | `AltPrmStability.jury_b0_minus_b2_pos` | FORMALIZED |
| **C1 / Theorem 3b** (Exact Quartic Cancellation & Positivity) | $2(d+2l)^4 - 8ld(d+2l)^2 - 16l^2(2l^2+2dl+d^2) = 2d^3(d+4l) > 0$ | `AltPrmStability.quartic_jury_cancellation`, `AltPrmStability.quartic_jury_strictly_positive` | FORMALIZED |
| **C2** (Empirical $\lambda + 1/2$ Pumping Scaling & Honest Falsification of Sealed `P2`) | `>11,500` games converge at $O(T^{-1})$; on `A1` ($T=500{,}000$), `rn(lam)/rn(0.5) = lam + 0.5 ± 0.02` with `slope = 1.000`, explaining `P2` falsification | `verify_dynamics()` in `verify_alt_prm_round26_v1.py` (`A1_scaling_law`, `K19_11000_comparison`) | REPORTED |
| **C3** (Exact Rational Jury Grid + Eq. 30 Calibration + `A1`/`K(19, 11000)` Witnesses) | Exact `Fraction` check of $P(1), -P(-1), b_0 \pm b_2$ across $\lambda \in \{1/3, \dots, 5\}$, Eq. 30 step-2 `(2/5, 3/10, 3/10, 0)`, and `A1`/`K19` numerical witnesses | `verify_jury_exact()`, `verify_dynamics()` vs `witnesses/alt_prm_stability_witnesses.json` | WITNESS_VERIFIED |
