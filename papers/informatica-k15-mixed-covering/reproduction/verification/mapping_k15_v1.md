# Mapping v1: `Brouwer-Ostergard-Wille (2004) / Kolev (2016) K(1,5)` <-> `K15_MIXED_COVERING`

STATUS: COMPLETE

- **References:** Bertolo–Östergård–Weakley (`2004`, JCD 12:157–176, cited baseline `K_{3,2}(5,1,1) in [45, 54]`); Kolev (`2016`, `Table 1`, `Prop. 2` non-Hamming `K(2,4)=36`); Kéri (`qtb` tables); Brouwer ternary packing bound `A_3(5,3) = 18`.
- **Verification Mapping:**
  - `verify_k15_v1.py` verifies `POSCTRL`s (`K(0,4)=9`, `K(2,4)=36`, `K(0,5)=27`, `K(1,4)=18`, `M=54` witness in `witnesses/k15_witnesses.json`), replays `inputs/a3_5_3_ge19.cnf` identically (`certified UNSAT` by `certificates/a3_5_3_ge19.drat` under `drat-trim` `s VERIFIED`), checks `A_3(5,3) = 18` `SAT` and exact `{1:3, 2:2, >=3:0}` ball overlaps, runs the `Spanning-Tree Excess` inequality eliminating `(20, 25)` at `M = 45`, solves the mixed van Wee LP (`43.063291`), solves concave-fiber `Haas(1,5,k=3)` `M <= 43` infeasibility, and solves `Z_3`-shift `w=1,2` exact `min = 54`.
  - Remaining `(21, 24)` / `(22, 23)` `M = 45` splits and overall `K(1,5) in [45, 54]` closure are isolated in claim `C3` (`OPEN`).
