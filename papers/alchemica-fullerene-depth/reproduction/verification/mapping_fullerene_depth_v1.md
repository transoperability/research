# Mapping v1: `Pastorek (arXiv:2609.02585v1)` <-> `ALCHEMICA_FULLERENE_DEPTH`

STATUS: COMPLETE

- **Source:** Jan Pastorek, *"Asymmetric depth of planar graphs, IPR fullerenes, and graphs of higher genus"*, `arXiv:2609.02585v1` (`2026-09-02`, Theorem 5, Definition 3, Table 1, Conjecture 1).
- **Witness & Script Mapping:**
  - `verify_pastorek_witness_g()` reproduces Pastorek's 20-vertex cubic non-planar girth-5 sharpness graph (`Theorem 5`) and verifies `|Aut(G)| = 1` with localized `k=3` partial automorphism behind a 2-edge interface `{(rho, x), (rho, y)}`.
  - `witnesses/ipr_n84_92_d23.json` (`13` asymmetric `d <= 3` IPR fullerenes for `n <= 92`) and `witnesses/n102_d23.csv` (`30` asymmetric `d <= 3` IPR fullerenes for `n = 102`) map directly to Pastorek's `buckygen -I` census counts (`n=84: 1`, `n=86: 2`, `n=88: 2`, `n=90: 4`, `n=92: 3 d2 + 1 d3`, `n=102: 10 d2 + 20 d3`).
  - `exhaustive_k1_k2()` exhausts all `k = 1` and `C(n, 2)` subsets on all `43` graphs (`39` total `k = 2` near-mirrors; `0` mixed/+1/noninv), and `check_ladder_motif()` verifies the `6`-vertex 3-rung mirror-defect ladder across all `13` `d = 2` fullerenes.
  - `witnesses/n84_92_d3_wit.txt` (`10` witnesses) and `witnesses/n102_d3_wit.txt` (`20` witnesses) are checked by exact backtracking isomorphism (`find_isomorphisms`) and orientation classifier `classify_pa`, including `S_1 != S_2` witnesses (`n=92 g#70`, `n=102 g#5`, `n=102 g#9`).
  - `raw/wl_fast_ball3.c` records the high-throughput C census tool used to gather all `445` (`n<=92`) and `1,652` (`n=102`) `k=3` statistics reported in `raw/REPORT.md` (unverified C-exhaustion beyond the `30` checked `k=3` witnesses is separated from `WITNESS_VERIFIED`).
  - `S_1 != S_2` general exclusion and `k=3` zero-intact-face Gate-1 closure are isolated in claim `C3` (`OPEN`).
