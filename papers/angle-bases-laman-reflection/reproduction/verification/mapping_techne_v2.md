# Mapping v2: arXiv:2611.02764v1 <-> l19_witness.json & TECHNE Verification Scripts

STATUS: COMPLETE

- **Source:** J. Huang, G. Jing, K. Zhao, Y. Song, *"Equivalent Graphical Conditions for Angle Rigidity and Angle-Based Network Localization"*, `arXiv:2611.02764v1` (2026-11-02).
- **Graph Indexing (`L_19`, §5):**
  - Paper uses 1-indexed cycles $V_C^1, \dots, V_C^{17}$ over vertices $\{1, \dots, 19\}$ with anchors $\mathcal{A} = \{3, 12, 10\}$.
  - `witnesses/l19_witness.json` and `techne_L19.py` shift every vertex index by `-1` to `0..18` (e.g., anchors `{3, 12, 10}` $\leftrightarrow$ `{2, 11, 9}`).
  - Graph has $|V| = 19$, $|E| = 35 = 2n - 3$, $|T_G| = 98$ angle triples $(i, j, k)$ with $(j,i),(j,k)\in E$ and $i < k$, and paper §4.2 reduced set upper bound $|\bar{\mathcal{T}}_{\mathcal{G}}| = 4n - 9 = 67$.
- **Angle Rigidity Matrix (`R_A(p)`):**
  - Signed-angle Jacobian row for angle $\theta_{ijk}$ uses exact $\mathbb{Q}$-rationals ($\frac{d\alpha_{ji}}{dp} - \frac{d\alpha_{jk}}{dp} = (-\frac{\Delta y_1}{d_1^2}, \frac{\Delta x_1}{d_1^2}) \dots$), which shares the exact row-space rank as the cosine Jacobian $\frac{d(\cos\theta_{ijk})}{dp}$ whenever $\sin\theta_{ijk} \neq 0$ (checked via non-collinearity $\Delta x_1 \Delta y_2 - \Delta y_1 \Delta x_2 \neq 0$).
- **Verified Claims vs Bounded Scope:**
  - `C1` (`IAR`): Exact $\mathbb{Q}$-rank = `2n - 4` across all `88/88` non-isomorphic Laman graphs (`n=3..7`, `70==70` cross-checked against `222,516` `deg>=2` graphs on `n=7`) and `34` on `L_19` (`iar_basis_34`).
  - `C2` (`GAR`): Adversarial multi-start numerical verification (`825` edge-vertex flips + half-plane flips + Gaussian restarts) on `adv_gar` (`36` angles vs `67`) and `n=4..6` (`17/17` graphs achieving `2n-4` on generic test configuration `p_all`), alongside a floating-point signed-ray check on $K_4 - e$ (`verification/scripts/techne_gar_n6.py`, lines 7--52, testing only the `4` two-triangle choices over `986` filtered placements: `891/986` yield a unique positive crossing for at least one of those `4` choices and `95/986` fail all `4` choices, without proving a minimum of `5` over all `70` four-angle subsets).
  - Scope limitation: `C1` covers infinitesimal angle rigidity (`IAR`) only and `C2` covers finite multi-start adversarial `GAR` checking for the `36`-angle witness; algebraic/Gröbner global `GAR` uniqueness over $\mathbb{R}^{38}$ and minimal `GAR` size on `L_19` between `34` and `36` are scoped out in `C3`.
