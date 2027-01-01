# Mapping v3: arXiv:2611.02764v1 <-> l19_witness.json, s36_counterexample.json & TECHNE Verification Scripts

STATUS: COMPLETE

- **Source:** J. Huang, G. Jing, K. Zhao, Y. Song, *"Equivalent Graphical Conditions for Angle Rigidity and Angle-Based Network Localization"*, `arXiv:2611.02764v1` (2026-11-02).
- **Graph Indexing (`L_19`, §5):**
  - Paper uses 1-indexed cycles $V_C^1, \dots, V_C^{17}$ over vertices $\{1, \dots, 19\}$ with anchors $\mathcal{A} = \{3, 12, 10\}$ (`0`-indexed: `{2, 11, 9}`).
  - `|V| = 19`, `|E| = 35 = 2n - 3`, `|T_G| = 98` angle triples, paper §4.2 bound `4n - 9 = 67`.
- **Verified Claims vs Bounded Scope:**
  - `C1` (`IAR`): Exact $\mathbb{Q}$-rank = `2n - 4` across all `88/88` non-isomorphic Laman graphs (`n=3..7`, `70==70` cross-checked against `222,516` `deg>=2` graphs on `n=7`) and `34` on `L_19` (`iar_basis_34`).
  - `C2` (`S36` local-vs-global separation & finite `GAR` tests): Exact `Fraction` check proves `S36` (`adv_gar`, 36 angles, `Q`-rank `34/34`) is **not** globally fixable at `p_19` (`s36_counterexample.json`: exact rational non-similar `Q` pinning `q_2=p_2, q_11=p_11`, flipping `(13,15)` to `(170018,-3107139)`, matching all 36 signed cosines). Numerical multi-start families (`edge_vflip 595`, `halfplane 80`, `gaussian 150`) are reported per family, including spurious converged roots (`e.g.` vertex 16 reflected across `p_0p_8`). `K_4 - e` (`verification/scripts/techne_gar_n6.py`, lines 7--52, floating-point signed-ray check over only the `4` two-triangle choices on `986` filtered placements) yields a unique positive crossing for at least one of those `4` choices in `891/986` cases and fails all `4` choices in `95/986` cases (without proving a minimum of `5` over all `70` four-angle subsets).
  - `C3` (`OPEN`): Minimal `GAR` size on `L_19` between `34` and `67` (`in particular whether any 34/35/36-angle subset globally fixes p_19`, excluding `S36`) remains open.
