
STATUS: COMPLETE

- Proof document: `proof_files/v8_selection_depth_proof.md`
- Lean formalization: `proof_files/DepthWeightedSelectionLB.lean` (pure `Init`, Lean `4.35.0`, zero `sorry`, zero axioms).
- Independent verifier: `verification/verify_v8_selection_v1.py` + `witnesses/v8_selection_depth_witnesses.json`.

| Claim / Section in Proof | Formalized / Verified Statement | Artifact Symbol / Check | Status |
|---|---|---|---|
| **C1 / Thm 1–3** (Horizon-Truncated Kraft–Fussenegger–Gabow Sandwich) | For every finite comparison tree `t` solving `(P, b)` and every horizon `k <= b`, `Phi P <= treeWeight Phi t k <= 2^b` under sub-additivity and leaf validity | `DepthWeightedSelectionLB.phi_le_treeWeight`, `treeWeight_le_two_pow`, `treeWeight_sandwich` | FORMALIZED |
| **C1 / Thm 4–5** (Proposition 8 Escape Chain & Remark 9 Arithmetic) | Strict chain `420 < 460 < 488 < 504 < 512` on `E(7, 4)`, Remark 9 bound `248381440 < 2^28`, and `2^10 < 1161 < 1214 < 1298 < 2^11 < 2^13` | `e7_4_strict_horizon_chain`, `remark9_and_r16_arithmetic` | FORMALIZED |
| **C2** (`R_{16}` Root Reduction `(16, 8) -> (14, 7)` & Honest `k=3,4` Gap) | `R_{16}` (`781` downsets) drops `w_A` (`>= 9` above) and `d_D` (`>= 8` below) with `0` comparisons to `(14, 7)` (`63/73` downsets, isolated `b_A`); `Upsilon_k` rises to `1298` at `k=2` and times out at `k >= 3` (`8s` cap), leaving `V_8(16) in {28, 29}` `OPEN` | `proof_files/v8_selection_depth_proof.md` §2 + `verify_r16_pilot()` | REPORTED |
| **C3** (Exact Cremer Calibration, `E(7,4) Upsilon_4=INF`, & `R_{16}` Witnesses) | Verifies `(E_16, 8) Phi*=4473040`, `(E_16, 7) Phi*=4752176`, `E(5,3)`, `E(6,3)`, `Upsilon_4(E_7, 4; 9) = INF`, `Fig. 1(c)` `(13,6)`, and `(R_{16}, 7)/(R_{16}, 8)` `Upsilon_{1,2}` | `verify_v8_selection_v1.py` vs `witnesses/v8_selection_depth_witnesses.json` | WITNESS_VERIFIED |
