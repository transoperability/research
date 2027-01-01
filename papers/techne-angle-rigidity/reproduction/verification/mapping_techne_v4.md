# Mapping v4: arXiv:2611.02764v1 <-> l19_witness.json, s36_counterexample.json & TECHNE Verification Scripts

STATUS: COMPLETE

- **Source:** J. Huang, G. Jing, K. Zhao, Y. Song, *"Equivalent Graphical Conditions for Angle Rigidity and Angle-Based Network Localization"*, `arXiv:2611.02764v1` (2026-11-02).
- **Graph Indexing (`L_19`, §5):**
  - Paper uses 1-indexed cycles $V_C^1, \dots, V_C^{17}$ over vertices $\{1, \dots, 19\}$ with anchors $\mathcal{A} = \{3, 12, 10\}$ (`0`-indexed: `{2, 11, 9}`).
  - `|V| = 19`, `|E| = 35 = 2n - 3`, `|T_G| = 98` angle triples, paper §4.2 bound `4n - 9 = 67`.
- **Verified Claims vs Bounded Scope:**
  - `C1` (`IAR`): Exact $\mathbb{Q}$-rank = `2n - 4` across all `88/88` non-isomorphic Laman graphs (`n=3..7`, `70==70` cross-checked against `222,516` `deg>=2` graphs on `n=7`) and `34` on `L_19` (`iar_basis_34`).
  - `C2` (`adv_gar` multi-start check vs `S36_alt` local-vs-global separation):
    - `adv_gar` (36 triples containing `(12, 13, 15)`, $\mathbb{Q}$-rank `34/34`) is checked numerically across three adversarial multi-start families (`edge_vflip 595`, `halfplane 80`, `gaussian 150`, per-family convergence counts reported without extrapolating algebraic global uniqueness over $\mathbb{R}^{38}$).
    - Replacing the single triple `(12, 13, 15)` by `(12, 13, 14)` yields `S36_alt` (also $\mathbb{Q}$-rank `34/34`), which is proved **not** globally fixable at `p_19` by exact `Fraction` counterexample `witnesses/s36_counterexample.json` (non-similar `Q_rational` pinning `q_2=p_2, q_11=p_11`, flipping `(13, 15)` to `(170018, -3107139)`) and corroborated by the vertex-16 `p_0p_8` spurious numerical root (independent numerical check).
    - `K_4 - e` (`verification/scripts/techne_gar_n6.py`, lines 7--52, floating-point signed-ray check over only the `4` two-triangle choices on `986` filtered placements) yields a unique positive crossing for at least one of those `4` choices in `891/986` cases and fails all `4` choices in `95/986` cases (without proving a minimum of `5` over all `70` four-angle subsets).
  - `C3` (`OPEN`): Exact minimal `GAR` size on `L_19` between `34` and `67` and any algebraic/Groebner global uniqueness proof over $\mathbb{R}^{38}$ (with `S36_alt` excluded) are explicitly unsettled.
