# Lean verification scope

Run with Lean 4.35.0 from the root of the extracted archive.

    lean -DwarningAsError=true certificates/AesMixColGlobalLB55.lean

The namespace is AesMixColGlobalLB55. In the following table c is a component size, t1 is the number of input marks, B is maxCompOut, and D is dp. All sizes are natural numbers.

| Lean declaration | Hypotheses and conclusion |
|---|---|
| comp_bound_t2_0 | c ≥ 1 and no output mark. If c = 1 then t1 ≤ 1. Otherwise, if t1 ≥ 2 then 2 t1 + 1 ≤ c, and otherwise t1 ≤ 1. Hence c − 1 + t1 ≤ B(c). |
| comp_bound_t2_1 | c ≥ 1 and one output mark. If c = 1 then t1 = 0. Otherwise, if t1 ≥ 1 then 2 t1 + 3 ≤ c. Hence c − 1 + t1 + 1 ≤ B(c). |
| dp_22_lt_32, dp_23_ge_32 | D(22) = 31 < 32 and D(23) = 33 ≥ 32, respectively. |
| dp_all_le22_lt32 | D(s) < 32 for every s ≤ 22. |
| dp_small_panel | D(11) = 15, D(12) = 16, and D(s) < 16 for every s ≤ 11. |
| maxCompOut_closed | B(c) = c + (c − 3) / 2 using truncated subtraction and integer division. |
| maxCompOut_superadd | B(a) + B(b) ≤ B(a + b). |
| partition_le_comp | For every list of sizes with sum s, the sum of B over the list is at most B(s). |
| aes_gate_bound, small_gate_bound | If the sum of B over a list is at least 32 or 16, respectively, then 32 + s ≥ 55 or 16 + s ≥ 28. |
| lb55_arith | 32 + 23 = 55. |

The file ends with kernel dependency reports for these declarations. The circuit-to-forest reduction and graph packing hypotheses are proved in the paper. The matrix rank, row weights and block ranks are checked independently of Lean by the Python replay.

Observed dependency report (exit status 0):

```text
'AesMixColGlobalLB55.comp_bound_t2_0' depends on axioms: [propext, Quot.sound]
'AesMixColGlobalLB55.comp_bound_t2_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'AesMixColGlobalLB55.dp_22_lt_32' depends on axioms: [propext]
'AesMixColGlobalLB55.dp_23_ge_32' depends on axioms: [propext]
'AesMixColGlobalLB55.dp_all_le22_lt32' depends on axioms: [propext]
'AesMixColGlobalLB55.dp_small_panel' depends on axioms: [propext]
'AesMixColGlobalLB55.maxCompOut_closed' depends on axioms: [propext, Quot.sound]
'AesMixColGlobalLB55.maxCompOut_superadd' depends on axioms: [propext, Quot.sound]
'AesMixColGlobalLB55.partition_le_comp' depends on axioms: [propext, Quot.sound]
'AesMixColGlobalLB55.aes_gate_bound' depends on axioms: [propext, Quot.sound]
'AesMixColGlobalLB55.small_gate_bound' depends on axioms: [propext, Quot.sound]
'AesMixColGlobalLB55.lb55_arith' does not depend on any axioms
```
