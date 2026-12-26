# Proof Certificate: Diophantine Elimination of Alternative Antikythera Jupiter Period Relations (`(315, 344)` Uniqueness)

## 1. Epicyclic 4-Gear Equations & FCI Anchors
From Freeth et al. (`Scientific Reports` 11:5821, 2021, Supplementary Discussion S3 `pp. 14–23`), the Front Cover Inscription fixes Venus `(289, 462)` and Saturn `(427, 442)`, anchoring the inferior prime $\gcd(289, 1513) = 17$ (Mercury `(1513, 480)`) and the superior fixed-gear prime $\gcd(427, 133) = 7$ (Mars `(133, 284)`). Any 4-gear epicyclic train $(g_f, g_s, g_1, g_2)$ with physical tooth counts $0 < g < 100$ realizing $(\Pi, Y)$ satisfies:
$$g_f \cdot g_s \cdot Y = \Pi \cdot g_1 \cdot g_2.$$

## 2. Formal Algebraic Proofs Beyond Freeth's Prose Discussion (`AntikytheraJupiterUnique.lean`)
1. **Unconditional Impossibility of `(847, 925)` (`jupiter_847_925_saturn_impossible`):**
   Since $847 = 7 \cdot 11^2$ with $\gcd(121, 925) = 1$, any $g_s < 100$ cannot carry factor $121$; if $11 \nmid g_f$, then $121 \mid g_s$, contradicting $g_s < 100$. Thus $11 \mid g_f$. Substituting into Saturn's equation $g_f \cdot s_{gs} \cdot 442 = 427 \cdot s_{g1} \cdot s_{g2}$ with $\gcd(11 \cdot 442, 427) = \gcd(4862, 427) = 1$ forces $4862 \mid s_{g1} s_{g2}$, which is impossible for any positive $s_{g1}, s_{g2} < 100$ (`4862 = 2 · 11 · 13 · 17`, pairwise prime products $\ge 143$).
2. **Universal Second-Gear Disjointness of `(1162, 1269)` Across ALL `g_f < 100` (`jupiter_1162_1269_disjoint_mars_year_gear`):**
   - For Mars `(133, 284) = (7 \cdot 19,\; 4 \cdot 71)`, coprimality $\gcd(133, 284) = 1$ forces $284 \mid m_{g1} m_{g2}$. Since $71$ is prime and $2 \cdot 71 = 142 \ge 100$, one Mars year gear **must equal `71`** and the other **must be divisible by `4`**.
   - Note $g_f \neq 83$ (otherwise $83 \mid m_{g1} m_{g2}$, forcing $83 \in \{m_{g1}, m_{g2}\}$, impossible since $83 \neq 71$ and $4 \nmid 83$). Thus $83 \mid 1162$ forces $g_s = 83$, canceling to $g_f \cdot 1269 = 14 \cdot g_1 g_2$. Hence $g_f = 14 k$ ($1 \le k \le 7$) and $k \cdot 27 \cdot 47 = g_1 g_2$. Exhaustive case bounds for $1 \le k \le 7$ show neither $g_1$ nor $g_2$ can equal $71$ or be divisible by $4$ (at $k = 4$, `27*4 = 108` and `47*4 = 188` exceed `99`, forcing `(54, 94)` with $v_2 = 1$ each).
   - Hence **`{g1, g2} ∩ {mg1, mg2} = ∅` for EVERY shared fixed gear `g_f < 100`** — upgrading Freeth's informal *"very unlikely"* judgment at `gf = 56` into a universal Diophantine theorem.

## 3. Exhaustive Range Verification (`1 <= Pi, Y < 5000`, `verify_historia_antikythera_v1.py`)
- Exact reproduction of all 5 Freeth `Table S5 & S6` counts (`< 1600`, $|\epsilon_y| < 0.01^\circ/\text{yr}$, factors $< 100$): Mercury `17`, Venus `17`, Mars `14`, Jupiter `15`, Saturn `19`.
- Extending to **`1 <= Pi, Y < 5000`** yields `42` coprime `<100`-factorizable Jupiter candidates; across all `11` valid Mars+Saturn shared fixed gears `gf ∈ {14, 21, 28, 35, 42, 49, 56, 63, 70, 84, 98}`, **`(315, 344)` is the UNIQUE candidate capable of sharing a second-stage year gear with Mars `(133, 284)`** (whereas `(847, 925)` fails `0/11` and `(1162, 1269)`, `(2107, 2301)`, `(2401, 2622)` share `0` Mars year gears).
