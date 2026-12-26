# Complete Structural and Continuous-Region Exclusion of Stable Non-Clique `n = 5` CTLNs

## 1. Unified Partition of All `9,607` Non-Clique Digraphs (`OEIS A000273`)
Across the entire continuous Geneson Theorem 4 open region $\{0 < \varepsilon < 1,\; 1 < q < 3 - \varepsilon\}$ ($\delta = q\varepsilon/(1-\varepsilon)$), all `9,608` canonical loopless `5`-vertex digraphs divide into:
- **`1` Clique ($K_5$):** Admits full-support Hurwitz-stable equilibrium (`POSCTRL`, `Z3_2var = sat`).
- **`8,922` (`92.87%`) Closed in `0.06s` by Three General Structural Theorems (verified in pure Lean 4.35.0 `CtlnStructuralExclusion.lean` for arbitrary $n$):**
  1. **Non-Adjacent Twin Pair Theorem (`4,216` digraphs, $n \ge 2$):** If $u \not\sim v$ share identical in-neighbors ($N^-(u) = N^-(v)$) or out-neighbors ($N^+(u) = N^+(v)$), then $e_u - e_v$ is a right (resp. left) eigenvector of $-K$ with exact eigenvalue $+\delta > 0$. Unconditionally unstable for all $\delta > 0$.
  2. **Directed 3-Cycle Module Theorem (`260` digraphs, $n \ge 3$):** If an unidirected `3`-cycle $C = (a \to b \to c \to a)$ has uniform external in-edges or out-edges, then $e_a + \omega e_b + \omega^2 e_c$ ($\omega = e^{2\pi i/3}$) gives a left/right complex eigenpair of $-K$ with real part $+(\delta - \varepsilon)/2 > 0$ ($\operatorname{Re} = \varepsilon(q + \varepsilon - 1)/2 > 0$ in $M_0 = (1-\varepsilon)K$). Unconditionally unstable for all $q > 1 - \varepsilon$.
  3. **Strict Row Domination Theorem (`4,446` digraphs, $n \ge 2$):** Since $K_{ij} \in \{1-\varepsilon, 1, 1+\delta\}$ obeys $1-\varepsilon < 1 < 1+\delta$, whenever row $u$ of $K$ dominates row $v$ entrywise ($K_{uj} \ge K_{vj}$ with strict inequality at some $j_0$), $1 = (Kx)_u > (Kx)_v = 1$ forbids any positive equilibrium $x > 0$.
- **`685` Remaining Digraphs (`685/685 UNSAT`, `0 sat`, `0 unknown` via 2-Var `e^k`-Reduced `Z3 QF_NRA`):**
  - `523` killed by positive equilibrium infeasibility ($\det(M_0) > 0$ & $\operatorname{adj}(M_0)_i > 0$ unsat),
  - `104` killed by Hurwitz $H_2 > 0$ & $a_3, a_4, a_5 > 0$ unsat,
  - `42` killed by Hurwitz $H_4 > 0$ unsat,
  - `16` killed by full `(a_1..a_5, H_2..H_4, adj) > 0` unsat.

## 2. Resolution of All `11` Previously `unknown` Boundary Branches (`this check`)
- `7` (`75710, 80615, 81379, 109559, 210349, 212287, 228671`): Non-Adjacent Twin Pair (`+\delta > 0`).
- `2` (`110007, 505855`): Directed 3-Cycle Module (`+(\delta-\varepsilon)/2 > 0`).
- `2` (`97261, 253563`): Degree-reduced Hurwitz $H_4 / \varepsilon^6 \le 0$ (`Z3 QF_NRA` `unsat_h4`).

## 3. Extracted ToT Technique ("기법 회수") & 3-Level Evaluation
- **Method:** **Spectral Module + Order-Domination Stratification + `e^k`-Reduced Exact 2-Var CAD** — eliminates `>92%` of digraphs via `O(n^3)` dimension-independent theorems (`Twin`, `3-Cycle Module`, `Row Domination`) before projecting the remaining few from `n+2` variables (`x, eps, delta`) down to `2` degree-reduced variables (`e, q`). Directly transfers to `n >= 7` CTLN and symmetric coupled ODE censuses.
- **TARGET LEVEL:** **Lv 57** (`n = 5` complete continuous closure of `Curto–Geneson–Morrison Conjecture 1.2` / `Six Is Minimal` independent verification).
- **ACHIEVEMENT LEVEL:** **Lv 57** (`9,607/9,607` closed with `0` grid assumptions, `0 sat`, `0 unknown` + Lean 4 general structural theorems; prior `Anonymous Zenodo 23089682 candidate` properly acknowledged).
- **POTENTIAL LEVEL:** **Lv 60~65** (applying the 3-theorem + 2-var sieve to `n >= 7` full/sub-support CTLNs).
