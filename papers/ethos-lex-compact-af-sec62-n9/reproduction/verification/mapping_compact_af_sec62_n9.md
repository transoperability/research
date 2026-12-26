# Mapping: `ETHOS_LEX_COMPACT_AF_SEC62_N9`

| Claim / Artifact Component | Lean 4 Symbol (`proof_files/CompactAFSec62N9.lean`) | Verifier Check (`verification/verify_compact_af_sec62_n9.py`) | Certificate / Raw LRAT |
| :--- | :--- | :--- | :--- |
| Compact AF looplessness & `stb ⊆ adm` | `compact_loopless`, `stb_is_adm`, `stg_domination_when_stb` | `is_loopless`, `is_prf_compact`, `eval_af` | `certificates/compact_af_sec62_n9_proof.md` |
| Canonical symmetric completion soundness | `canonical_sym_soundness`, `canonicalSymAtt_afAtt` | `F_na9` positive control | `certificates/compact_af_sec62_n9_proof.md` |
| General `1`-blocker obstruction to `stb` & `stg` | `one_blocker_not_stb`, `one_blocker_not_stg` | `check_one_blocker` + negative control | `certificates/compact_af_sec62_n9_proof.md` |
| Minimal `n = 9` separation witnesses (`t=5, 4, 2`) | `fPrf9T5_witness`, `fPrf9T4_witness`, `fPrf9T2_witness`, `checkPrf9_eq_checkPrf`, `fam9T5/T4/T2_neither_stb_nor_stg` | `verify_witness` (`3/3`) + `wit_t{5,4,2}_nost{b,g}.lrat.xz` | `raw/wit_t{5,4,2}_nost{b,g}.lrat.xz` |
| Section 6.2 `t=8,7,6` & Branch `(A)` `t=1` UNSAT | `stg_domination_when_stb` + `one_blocker_not_stg` (`-wa` reduction) | `verify_lrat_bytes` on `t8`, `t7_nowa`, `t6_nowa`, `A_t1` | `raw/t8.lrat.xz`, `raw/t7_nowa.lrat.xz`, `raw/t6_nowa.lrat.xz`, `raw/A_t1.lrat.xz` |
| Positive & Negative Controls | `compact_loopless`, `one_blocker_not_stg` | `posctrl=4/4`, `negctrl=4/4` (self-loop, broken blocker, corrupt hint, truncated LRAT) | `ETHOS_SEC62_N9_VERIFIED` |

STATUS: COMPLETE
