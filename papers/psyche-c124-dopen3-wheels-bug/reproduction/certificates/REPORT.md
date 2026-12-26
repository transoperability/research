# Exact Determination of d_open(C_{24}+{124}) = 3 and 31 Table Entries with Wire-Wheel Witnesses in arXiv:2108.04995

## 1. Main Theorems

### Theorem 1 (Three-Cone Planar Separation Theorem; `d_open(C_4^{sub}) = 3`, `d_open(C_{24}+{124}) = 3`)
Let $C_4^{\mathrm{sub}} = \{\emptyset, \{1\}, \{3\}, \{5\}, \{6\}, \{1,3\}, \{1,5\}, \{1,6\}, \{3,5,6\}\}$. Then $d_{\mathrm{open}}(C_4^{\mathrm{sub}}) = 3$.
Since $(C_{24} + \{124\})|_{\{1,3,5,6\}} = C_4^{\mathrm{sub}}$ and $C_{24} + \{124\}$ admits an exact rational 3D open polyhedral realization (`polys_124`: 10 witnesses, 53 forbidden masks, 240 exact Farkas leaves), it follows immediately that:
$$d_{\mathrm{open}}(C_{24} + \{124\}) = 3.$$
Furthermore, **22 of the 96** "Unknown" 5-maximal minimal codes on 6 neurons in Ruys de Perez–Matusevich–Shiu (`arXiv:2108.04995` Table 1) contain a 3-petal sunflower $(S_1, S_2, S_3)$ with pairwise intersection equal to hub $H$ and a disjoint transversal face $R$ ($U_R \cap U_H = \varnothing$, $U_R \cap U_{S_i} \neq \varnothing$ for $i=1,2,3$), forcing $d_{\mathrm{open}}(C) \ge 3$ for all 22 codes.

#### Proof of $\mathbb{R}^2$ Impossibility
Suppose for contradiction that open convex sets $U_1, U_3, U_5, U_6 \subset \mathbb{R}^2$ realize $C_4^{\mathrm{sub}}$ (or any 3-sunflower + disjoint transversal $(R, S_1, S_2, S_3)$ with $U_R \cap T = \varnothing$, $T = U_3 \cap U_5 \cap U_6 = U_3 \cap U_5 = U_3 \cap U_6 = U_5 \cap U_6 \neq \varnothing$).
1. Pick $p_0 \in T$ and $p_j \in U_1 \cap U_j$ for $j \in \{3,5,6\}$.
2. Replace every $U_i$ by $\tilde{U}_i = U_i \cap B(0, R)$ for $R > \max(\|p_0\|, \|p_3\|, \|p_5\|, \|p_6\|) + 1$. Each $\tilde{U}_i$ is bounded, open, convex, still contains $p_0, p_j$, and obeys $\tilde{U}_i \cap \tilde{U}_j = \tilde{T} = T \cap B(0, R)$ and $\tilde{U}_1 \cap \tilde{T} = \varnothing$.
3. Since $\tilde{U}_1$ and $\tilde{T}$ are disjoint non-empty open convex sets in $\mathbb{R}^2$, Hahn–Banach gives a line $\{y = 0\}$ with $\tilde{T} \subset \{y < 0\}$ and $\tilde{U}_1 \subset \{y > 0\}$.
4. Choose $0 < \epsilon < \min(y(p_3), y(p_5), y(p_6))$ and let $L_\epsilon = \{y = \epsilon\}$. Each segment $[p_0, p_j] \subset \tilde{U}_j$ hits $L_\epsilon$ at a unique point $(s_j, \epsilon) \in \tilde{U}_j \cap L_\epsilon$. Because $\tilde{T} \cap L_\epsilon = \varnothing$, $s_3, s_5, s_6$ are pairwise distinct. By relabeling $\{3,5,6\}$ symmetrically, $s_3 < s_6 < s_5$.
5. Let $K = \overline{\tilde{T}} \subset \{y \le 0\}$ (compact convex with non-empty interior $\tilde{T}$). Let $g(x,y) = (x - s_6)/(\epsilon - y)$ be continuous on $K$, attaining its minimum $m_L < m_R$ on $K$. Pick $q_L = (x_L, y_L) \in K$ achieving $g = m_L$ with maximum $y_L$, and $q_R = (x_R, y_R) \in K$ achieving $g = m_R$ with maximum $y_R$.
6. By Lean-verified `three_cone_crossing_left` (when $y_L \le y_R$) or `three_cone_crossing_right` (when $y_R \le y_L$), the intersection point $w$ of segment $[q_R, (s_3, \epsilon)]$ with line $(q_L, (s_6, \epsilon))$ (or $[q_L, (s_5, \epsilon)]$ with $(q_R, (s_6, \epsilon))$) lies strictly in the open segment $(q_L, (s_6, \epsilon))$ (resp. $(q_R, (s_6, \epsilon))$) with $y(w) > \max(y_L, y_R)$.
7. By the Convex Accessibility Lemma (any open segment between $\overline{U}$ and an interior point of open convex $U$ lies in $U$), $w \in \tilde{U}_3 \cap \tilde{U}_6$ (resp. $\tilde{U}_5 \cap \tilde{U}_6$). Yet $y(w) > y_L$ on line $g = m_L$ (resp. $y(w) > y_R$ on $g = m_R$) implies $w \notin K$, hence $w \notin \tilde{T}$, contradicting $\tilde{U}_3 \cap \tilde{U}_6 = \tilde{U}_5 \cap \tilde{U}_6 = \tilde{T}$. $\square$

### Theorem 2 (31 Table Entries with Wire-Wheel Witnesses in `arXiv:2108.04995` Tables 1 & 2)
In `WheelsCode/GitHub_WIRE_WHEEL_6.sage` (`lines 81–83`), `check_TreeLink(C)` passed `Ccomp = Delta \ C` (`non-codewords only`) instead of `Delta` (`faceListDelta`) to `findSunflowers`, violating Definition 4.8 of arXiv:2108.04995v2 (`def:wireWheel`, which permits arbitrary $\sigma_1, \sigma_2, \sigma_3 \in \Delta(\mathcal{C})$). Fixing this filter uncovers **31 table entries with wire wheels** classified as `"Unknown"`:
- Table 1 (`FiveFac`, 5 maximal codewords): **2** (`FiveFac499`, `FiveFac505`), changing row `Wire wheel only` from `0` to `2` (`Unknown` 96 $\to$ 94).
- Table 1 (`SixFac`, 6 maximal codewords): **9** (`Wire wheel only` 1 $\to$ 10).
- Table 1 (`SevenFac`, 7 maximal codewords): **14** (`Wire wheel only` 1 $\to$ 15).
- Table 2 (`Pure2D`): **6** (`Unknown` 1004 $\to$ 998).


The two table listings share five codes up to relabeling. The 31 entries give 26 distinct equivalence classes.
