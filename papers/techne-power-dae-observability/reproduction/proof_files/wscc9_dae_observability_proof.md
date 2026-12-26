# Proof & Structural Observability Certificate: WSCC 9-Bus Full DAE Prolongation and 512-Subset Classification

- **Bundle ID:** `POWER_DAE_OBSERVABILITY`
- **Target Card:** `target card`
- **Primary Reference:** A. Kandivalasa & M. Netto, `arXiv:2611.28305v1` (2026-11-20), `§V–§VI`, `Table I`, `case2a/2b_wscc9_symbolic.m`.

## 1. Resolution of the `Case 2B` 11-Dimensional Rank Deficit
1. At $q = 0$, dropping generator bus `3` (`S = {1,2}`) expands the WSCC 9-bus latent vector from `69` to `75` (adding $V_3, \theta_3, I_3, \phi_3$ via $\sin/\cos$ pairs) and adds `2` unit-circle equations (`62` total equations, `rank = 60`, initial deficit `15`).
2. In `case2b_wscc9_symbolic.m` (`authors_stator_only`), each prolongation $q \in \{1,2,3\}$ differentiates ONLY the `6` machine stator equations plus the `2` unit-circle equations at bus `3` (`+8` equations vs `+6` bus-3 derivatives). At $q=1,2$, the `6` stator equations and `2` unit circles at most eliminate `2` defects per step (`15 -> 13 -> 11`). Because the `4` generator-3 stator equations at order $q=3$ give no independent algebraic constraint on the remaining higher derivatives of bus 3 without differentiating the network coupling $(P_3, Q_3, P_9, Q_9)$, the defect stalls at `11` (`rank = 82/93`), with free basis `['d1I3', 'd2V3', 'd2Ct3', 'd2I3', 'd2Cp3', 'd3V3', 'd3St3', 'd3Ct3', 'd3I3', 'd3Sp3', 'd3Cp3']`.
3. Under **full DAE prolongation** (`full_DAE_prolongation`), each step $q \in \{1,2,3\}$ additionally differentiates all `18` network $(P_b, Q_b)$ power-balance relations plus all unmeasured bus unit circles (`62 -> 94 -> 126 -> 158` equations vs `75 -> 99 -> 123 -> 147` unknowns). At $q=3$, `158 >= 147` achieves exact generic column rank **`147/147` (`defect = 0`)** — proved identically modulo `P1=2147483647` and `P2=2147483629` and cross-checked at $q=1$ (`94x99`, rank `90`) via pure SymPy rational `QQ` `DomainMatrix`.

## 2. Complete `512`-Subset PMU Observability Taxonomy (`q <= 3`)
Under `full_DAE_prolongation` on WSCC 9-bus (`branches = {(1,4), (2,7), (3,9), (4,5), (4,6), (5,7), (6,9), (7,8), (8,9)}`, generators `{1,2,3}`, loads `{5,6,8}`):
- **Observable (`481 / 512`):** Minimum PMU cardinality is **`|S*| = 2`** (`18` observable pairs: the `3` generator pairs plus the `15` `{generator, non-adjacent bus}` pairs). All `382/382` placements of size $|S| \ge 4$ are generically observable.
- **Unobservable (`31 / 512`):** Exact classification:
  1. `|S| = 0`: `defect = 21` (`1` subset `{}`).
  2. `|S| = 1`: `defect = 6` if generator (`{1},{2},{3}`), `defect = 13` if non-generator (`{4..9}`).
  3. `|S| = 2`: `defect = 6` on the `3` generator + sole-neighbor pairs `{1,4}, {2,7}, {3,9}`; `defect = 5` on all $\binom{6}{2} = 15$ non-generator pairs.
  4. `|S| = 3`: `defect = 5` exclusively on the `3` single-corridor triples `{4,5,7}`, `{4,6,9}`, `{7,8,9}`; all remaining `81/84` triples (`56` with $\ge 1$ generator + `25` corridor-spanning non-generator triples such as `{5,6,8}` or `{4,7,9}`) achieve `defect = 0`.
