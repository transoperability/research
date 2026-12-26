# Preseal — this check (`LINGUA-superpermutation-n6`: Minimal Superpermutation Lower Bound `n=6`)

- **Timestamp:** `2026-12-01 00:56 KST` (`the author` on `the computer`)
- **Card:** `target card`
- **Primary Sources:**
  - Robin Houston (`arXiv:1408.5108`, 2014): `L(6) <= 872` explicit string (§3).
  - Anonymous 4chan Poster, Houston, Pantone, Vatter (`OEIS A180632`, Oct 2018): `L(n) >= n! + (n-1)! + (n-2)! + n - 3` (`L(5) >= 152` vs true `153`; `L(6) >= 867` vs best known `872`).
  - Engen & Vatter (`arXiv:1810.08252`).
- **Pilot & Hypothesis:**
  1. **Scale Calibration (`POSCTRL`):** Independently verify Houston's length-`872` string covers all `720` permutations of `[1..6]`, and reproduce `L(3)=9, L(4)=33, L(5)=153` on the exact weighted permutation-overlap ATSP digraph $G_n$.
  2. **Structural Cycle-Slack & Held–Karp Polytope Attack (`n=5 -> n=6`):**
     - Analyze why HPV Theorem 2 (`152` for `n=5`, `867` for `n=6`) has `slack = 1` at `n=5`, and compute exact Directed Assignment / Subtour-Elimination (`Held–Karp`) LP relaxations + exact `w <= 2` (`1`-cycle + `2`-cycle) quotient graph cuts / MILP lower bounds on $G_5$ (`120` vertices) and $G_6$ (`720` vertices, collapsed to `120` `1`-cycles).
     - **Breakthrough Condition:** If any valid LP cutting-plane / rational dual Farkas certificate proves `L_HK(6) > 867` (forcing **`ceil(L_HK) >= 868`**!), we obtain a rigorous hand/machine-verifiable improvement of the `2011/2018` `867` lower bound! Otherwise, measure exact LP/subtour gap (`<= 867`?) + exact cycle-slack structure cleanly (`n=6` lower bound `OPEN`).
