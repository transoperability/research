# Proof Mapping — MATHEMATICA_POLYGON_CUTOFF

STATUS: COMPLETE

## Claim-to-Artifact Correspondence
- **C1 (Uniform Cutoff Reduction $t \ge 79$):**
  - Informal theorem: Every integer $t \ge 79$ ($u = t + 2 \ge 81$) admits an odd coprime three-fibre sum cover $B \subset \mathbb{Z}_{3qr}$ of size $u$ exceeding $\max\{6t, (t+4)(t+3)/4\}$, lowering `Theorem S8.2` of `arXiv:2611.38615v1` from $t \ge 156$ to $t \ge 79$.
  - Formal Lean 4 theorem: `uniform_u_cutoff_ge_81` in `verification/PolygonCutoffBounds.lean` (built from `coprime_6m1_6m7`, `coprime_6m1_6m_minus1`, `coprime_6m5_6m_minus1`, `coprime_6m5_6m1`, `case1_bounds`–`case4_bounds`).
  - Independent verification: `verification/verify_polygon_cutoff.py` checks explicit CRT sets $B$ for all $77$ values $79 \le t \le 155$ against `raw/cutoff_witnesses.json`.
- **C2 (Sub-Cutoff Explicit Closures $26$ Extra Defects in $[35, 77]$ & Strict Witness $(13, 6)$):**
  - Formal Lean 4 theorem: `witness_w13_k6_strict` and `witness_fitch_w53_k12_strict` (`by decide`) in `verification/PolygonCutoffBounds.lean`.
  - Witness + checker: `raw/cutoff_witnesses.json` (`sub79`, 26 entries) + `verification/verify_polygon_cutoff.py` directly checking $B + B = \mathbb{Z}_M$ and $M - u > \max\{6t, (t+4)(t+3)/4\}$.
- **C3 (Strict Sum-Cover UNSAT Certificates at $(19, 7)$ and $(23, 8)$):**
  - Certificates: `certificates/sc_19_7.cnf`, `certificates/sc_19_7.drat`, `certificates/sc_23_8.cnf`, `certificates/sc_23_8.drat` (`drat-trim`: `s VERIFIED`).
  - Checker: `verification/verify_polygon_cutoff.py` (`drat_certs=2/2`, `boundary_checks=4/4`).
