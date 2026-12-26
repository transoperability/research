# Formal Verification Mapping — `ALCHEMICA_FULLERENE_DEPTH_GATE1`

| Formal Symbol (`FullereneGate1Theory.lean`) | Mathematical Meaning | Scope / Axioms |
| :--- | :--- | :--- |
| `FullereneGate1.patch_curvature_identity` | $V_1+p_5+p_6=E_1+1$, $2E_1+d_2=3V_1$, $5p_5+6p_6+d_2+d_3=2E_1 \implies d_2+p_5=d_3+6$ | Arbitrary `Nat` (`propext, Quot.sound`) |
| `FullereneGate1.single_face_cut_size` | $d_2+p_5=6, p_5 \le 1 \implies d_2 \in \{5,6\}$ | Arbitrary `Nat` (`propext, Quot.sound`) |
| `FullereneGate1.one_cut_cyclic_impossible` | $7 \le c_1, 7 \le c_2, c_1+c_2+2e_U \le 12 \implies \bot$ | Arbitrary `Nat` (`propext, Quot.sound`) |
| `FullereneGate1.parallel_edge_multiface_impossible` | $7 \le k_1+2, 7 \le k_2+2, k_1+k_2 \le 9 \implies \bot$ | Arbitrary `Nat` (`propext, Quot.sound`) |
| `FullereneGate1.two_cut_rigid_margin` | $7 \le k_1+a_K, 7 \le k_2+b_K, k_1+k_2+a_K+b_K+2e_U \le 15, a_K+b_K \le 6 \implies e_U=0 \land 5 \le a_K+b_K \land 8 \le k_1+k_2$ | Arbitrary `Nat` (`propext, Classical.choice, Quot.sound`) |
| `FullereneGate1.leaf_side_budget` | $s_{R_1}+s_{R_2} \le 3, 2 \le s_{R_1} \implies s_{R_2} \le 1$ | Arbitrary `Nat` (`propext, Quot.sound`) |

Note on `Core_3` suppression in `verify_fullerene_gate1.py`: during degree-2 suppression (`a, b = nb[u]`), repeated-neighbor configurations (`a == b`) remove both incidences cleanly (`nb[a] = [w for w in nb[a] if w != u]`), so no self-loop is created by suppression, while `u in nu` (`"loop"`) acts as a defensive final check alongside `"par"` (`len(set(nu)) != 3`).

STATUS: COMPLETE
