# Formalization Scope Mapping — `VitaXorBnAllK.lean`

STATUS: COMPLETE
- **Module:** `verification/VitaXorBnAllK.lean` (`Init`-only Lean 4, `0 sorryAx`, `-DwarningAsError=true`)

## Exact Mapping of Formalized Claims (`C1`)

1. `VitaXorBnAllK.frob_sq_add`, `sumF_frob_sq`, `frob_pair_half_sq`:
   Universal Frobenius squaring identities and periodic half-shift cancellation `(P^k + P^{2t+k})^2 = 0` when `P^{4t} = 1` over arbitrary characteristic-2 commutative rings `Char2Ring R`.
2. `VitaXorBnAllK.thm_A_even_sq`, `VitaXorBnAllK.thm_A_even_reconstruct`:
   Exact shift-algebra proofs for all `m >= 1, t >= 1` (`k = 2m` even) that `matAEven P t m ^ 2 = 1 + P^2` and `matAEven` reconstructs `P` from `A` and `R = P^2`.
3. `VitaXorBnAllK.thm_A_odd_sq`, `VitaXorBnAllK.thm_A_odd_reconstruct`:
   Exact shift-algebra proofs for all `m >= 1, t >= 1` (`k = 2m+1` odd) that `matAOdd P t m ^ 2 = P^2` and `matAOdd` reconstructs `P` from `A` and `R = P^2`.
4. `VitaXorBnAllK.rank1_bridge_alpha_split`:
   Exact binary PBH splitting `alpha = xor yA0 yH0` under `yH0 = false`.
5. `VitaXorBnAllK.s4_weight_bound_pigeonhole`:
   Universal arithmetic inequality `5 + 3 + 3 < m - 1` for all `m >= 13`.
6. `VitaXorBnAllK.old_4t1_t196_negctrl`, `permB_4t1_res_ord5`, `c4t2_factor_ord127`, `c4t3_factors_orders`, `f2Mod14_check_pows_part1`, `part2`, `part3`, `f2Mod14_check_ord5461_a`, `f2Mod14_check_ord5461_b`, `f2Mod14_check_ord5461`:
   Kernel-verified (`decide`) multiplicative order bounds in `F_2[x]` for `0x169`, `0x1f`, `0xe5`, and `0x688d`.
