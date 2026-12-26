# Verification map

Run from the unpacked archive.

| Claim | Check |
| --- | --- |
| C1. Component dominance, C9 empty strict core, C10 empty ordinary core | Lean 4.35.0, `lean -DwarningAsError=true proof_files/AhgAvgEqCycles.lean`. The kernel checks the component inequality and the arc deviations of sizes 2–4 on all 512 C9 and 1,024 C10 cut masks. The paper gives the reduction from arbitrary partitions and the exact utility-shift identity. |
| C2. All eight-vertex graph witnesses | `python3 -I -B verification/verify_ahg_avg_eq_core.py` tests the six stability witnesses on each input graph and verifies in pure Python that all 12,346 input graphs are pairwise non-isomorphic, exhausting all 12,346 isomorphism classes on eight vertices (OEIS A000088). |
| C3. Remaining questions | Order-nine C++ census counts are observations awaiting graph-by-graph witness replay. |
| C4. C9 ordinary-core classification and positive controls | The same Python verifier checks all 21,147 C9 partitions and all 115,975 C10 partitions. It compares the C9 survivors with the ten specified partitions and checks the cycle controls against every nonempty coalition. |
| C5. Six-model component dominance (Corollary 2) | Analytic proof in Section 3 (`cor:six-models`) quantifying exact shifts (`|B|-|K|` in EQ; `>= w(|B|-|K|)` in SF; `>= |B|-|K|` in AL), matching Lean 4.35.0 kernel check for avg-EQ. |
| C6. All-order cycle classification (Theorem 5) | `python3 -I -B verification/verify_all_cycles_strict_core.py` checks 14 symbolic linear-polynomial inequalities valid for all `n >= 11`, exhaustive `2^n-1` coalition checks for `n in {1..8, 11, 12}`, all connected coalitions for `11 <= n <= 40`, and 4 negative controls. |
| C7. All 2-regular graphs, isolated-player thresholds, and single chords (Theorem 6, Corollary 7, Proposition 8) | `python3 -I -B verification/verify_2regular_and_chorded_20261214.py` checks 728 component instances (`3 <= m <= 34`), all 1,024 edge masks on `C_10 ⊔ K_1` (`0` strict-core, `6` distinct ordinary-core partitions from `16` masks), all 7 chorded-cycle witnesses against `2^n-1` coalitions, and 3 negative controls. |
| C8. `O(1)` decision on cycles and 2-regular graphs (Corollary 10) | Direct consequence of Theorems 5 and 6. |

The earlier order-three through order-seven replay is available at doi:10.5281/zenodo.24705094, in `verification/verify_ahg_strict_core_v1.py` in that archive.
