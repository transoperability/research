# Exact 1-to-1 Symbol & Claim Mapping (`ANTHROPOS_AHG_STRICT_CORE`)

STATUS: COMPLETE

| Source / Paper Concept (`arXiv:2511.22370v1`) | Mathematical Object / Formula | Lean 4 Symbol (`AhgStrictCore.lean`) | Independent Checker (`verify_ahg_strict_core_v1.py`) |
| --- | --- | --- | --- |
| Observation 3.1 subgraph cardinality bound | $\|V_C\| + \alpha \|E_C\| \le k + \alpha \binom{k}{2}$, $\delta(H_C) \ge k - 1$ | `observation_3_1_bound` (`v, e, k, alpha`) | Checked on all reduction subgraphs `K_4`, `K_4-e`, `K_5`, `K_5-e` |
| Strict-core tie boundary $\|C\| = k'$ under excess degree | $\exists v \in V_C:\ \deg_{H_C}(v) \ge k \implies \|V_C\| + \alpha \|E_C\| > k'$ | `strict_core_degree_excess_impossible` (`k \ge 4, \alpha \ge 2`) | Checked algebraically & on `K_5` (`alpha=5`) and `K_4` (`alpha=3`) |
| Selfish-First (`min-SF`/`avg-SF`) strict-core reduction size | $k' = k + k\binom{k}{2}$ (`A_e` strict gain `(k-1)n-(k'-k) > (k-4)n`) | `sf_strict_core_kclique_cap` (`v + k*e <= k + k*(k*(k-1)/2)`) | Checked `K_5` blocking coalition `C` (`\|C\| = 55 = k'`) and `K_5 - e` non-existence |
| Minimal empty strict core (`min-EQ`, $n=3$) | $P_3 = (\{0,1,2\}, \{01,12\})$: all $B_3=5$ partitions weakly blocked | `p3_min_eq_strict_core_empty` | `n=3..6` full census (`1, 3, 14, 67`) + `n=7` (`471` verified blocking witnesses) |
| Minimal empty strict core (`min-AL`, $n=5$) | Butterfly $K_1 + 2K_2$ (`01,04,14,23,24,34`): all $B_5=52$ partitions weakly blocked | `butterfly_n5_min_al_strict_core_empty` | `n=3..6` full census (`0, 0, 1, 5`) + `n=7` (`35` verified blocking witnesses) |
