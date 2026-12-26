# Certificate: `ETHOS_LEX_COMPACT_AF_SEC62_N9`

- **Attack Convention:** `att[i]` encodes outgoing attacks of argument `i` (bit `j` of `att[i]` is `1` iff `i` attacks `j`).

1. **Lean 4 Verification (`proof_files/CompactAFSec62N9.lean`, Lean 4.35.0, `Init`-only, `0 sorryAx`):**
   - `compact_loopless`, `stb_is_adm`, `stg_domination_when_stb`, `canonical_sym_soundness`, `one_blocker_not_stb`, `one_blocker_not_stg` (requires only `coOccur fam b b = true`, with no global looplessness hypothesis), `checkPrf9_eq_checkPrf`.
   - Kernel-checked `n = 9` separation witnesses (`fPrf9T5_witness`, `fPrf9T4_witness`, `fPrf9T2_witness`) establishing `prf(F) = fam`, `stb(F) != empty`, and `oneBlocker 9 fam E b = true`, yielding `fam9T{5,4,2}_neither_stb_nor_stg`: for every AF $G$ with `fam subseteq cf(G)`, neither `E in stb(G)` nor `E in stg(G)` holds.

2. **Zero-Trust Pure-Stdlib Python Verification (`verification/verify_compact_af_sec62_n9.py`, `-I -B -O`):**
   - Independently evaluates `eval_af` for `F_prf9_t5`, `F_prf9_t4`, `F_prf9_t2`, and asymmetric `stb` witness control `F_na9`.
   - Replays `10` Zero-BreakID (`kissat --plain` -> `drat-trim -L`) pure-RUP LRAT UNSAT certificates (`46,113` total RUP addition steps):
     - `raw/t8.lrat.xz` (`5,875` RUP steps / `10,666` LRAT lines)
     - `raw/t7_nowa.lrat.xz` (`14,846` RUP steps / `23,414` LRAT lines)
     - `raw/t6_nowa.lrat.xz` (`24,011` RUP steps / `38,007` LRAT lines)
     - `raw/A_t1.lrat.xz` (`1,329` RUP steps / `2,398` LRAT lines)
     - `raw/wit_t5_nostb.lrat.xz` (`1` RUP step / `2` LRAT lines), `raw/wit_t5_nostg.lrat.xz` (`7` RUP steps / `14` LRAT lines)
     - `raw/wit_t4_nostb.lrat.xz` (`1` RUP step / `2` LRAT lines), `raw/wit_t4_nostg.lrat.xz` (`21` RUP steps / `42` LRAT lines)
     - `raw/wit_t2_nostb.lrat.xz` (`1` RUP step / `2` LRAT lines), `raw/wit_t2_nostg.lrat.xz` (`21` RUP steps / `41` LRAT lines)
   - Passes `posctrl=4/4` and `negctrl=4/4`.

3. **Exact Open Boundary (`C3`):**
   - Full LRAT certification of `t_stb in {2, 3, 4, 5}` (especially `BH_tight` Branch `(B)` at `t_stb = 3`, which ran to `it = 3,492` with `0` non-`stb` hits in `100.03s`) remains open (`C3`).
