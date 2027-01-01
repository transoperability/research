# Frontier Mapping — `R(B4, B7)` (last peer-reviewed state: `22 <= R(B4, B7) <= 23`)

- **Verified in This Archive (Analytical + Pure-Python):**
  - Explicit 21-vertex `(B_4, B_7)`-avoiding witnesses: `LMPV_21_red` (`arXiv:2407.07285v1` App. A, 80 red triangles) and `IND_21_red` (`n=21, max_r=3, max_b=6`, 83 red triangles), both with degree distribution `{8^4, 9^16, 10^1}`, plus `graph6` round-trip verification and exhaustive zero 1-vertex extension verification (`verify_ramsey_104.py`).
  - Complete `R(B_4, B_6) <= 22` Goodman proof (`+110 > 0`) and `R(B_4, B_5)` analytical `D <= 8` elimination.
  - Exact Goodman-Pigeonhole reduction on `K_{22}`: `sum_v [(d_v - 10)^2 + (sigma_R(v)+sigma_B(v))/3] = 44`, eliminating `D <= 8` (`88 > 44`), partitioning all `n=22` candidates into 16 `(d_v, e_R, e_B)` cases (`d_v in {9,10,11}`), establishing slack parity, `k_min = 6` globally (`k_min = 11` at `Delta_R = 9`), and `2,541` admissible degree distributions under `5 <= d_v <= 11` and `Delta_R in {9,10,11}` (`verify_ramsey_105.py`).
  - `C_BEST_ERR2_n22` (`n=22` near-witness): `max_r=4` on `{9,13}` and `{13,16}`, `max_b=6` (`0` blue violations), degree multiplicities `7^1, 9^3, 10^{18}`, Goodman sum `44`, and no `(4,7)`-avoiding repair within `4` edge-color changes (`13,380` states, `verify_ramsey_106.py`).
- **Author-Recorded SAT/DRAT Eliminations (Certificates Not Bundled in This Archive):**
  - Local `d=3,4` and `d=14,15,16`, global `D=13` and `D=12`, `LMPV_21 + 1`, symmetry orbits, and `R(B_4, B_5)` (`D=9..18`). Pre-generated CNF/DRAT certificate files are not included in this archive; the optional replay script in `verification/SAT_REPLAY.md` prints these formulas with `--sat` and checks them with `kissat` and `drat-trim` if installed on `PATH`.
- **Reported Without Independent Replay:**
  - `(11, 15, 30)` refutation (`27.14s`), `6/21` cubic-graph shards of `(11, 16, 30)`, and `233,303,606`-step tabu/Metropolis search trajectory.
- **Literature Note (December 2026):**
  - Two unrefereed December 2026 preprints (`10.5281/zenodo.25073636`, `10.5281/zenodo.25435254`) claim `R(B_4, B_7) = 22` by computer-assisted case exclusion. Neither has undergone peer review, and this archive neither uses nor checks those claims.
