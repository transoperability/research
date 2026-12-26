# Verification Mapping (`ETHOS_LEX_COMPACT_AF_STG7`)

STATUS: COMPLETE


| Claim | Formal / Verified Object | Artifact & Check |
|---|---|---|
| `compact_loopless_of_stg` | Any `stg`-compact AF has no self-loops | `proof_files/CompactAFStg7.lean` (`0 sorryAx`) |
| `stg_eq_stb_of_nonempty` | Nonempty `stb` implies `stg = stb` | `proof_files/CompactAFStg7.lean` (`0 sorryAx`) |
| `stg_antichain` | `stg(F)` is an antichain | `proof_files/CompactAFStg7.lean` (`0 sorryAx`) |
| `n=1..4` exact collapse | `4,165` loopless AFs: `Sigma^stg == Sigma^stb` | `verification/verify_compact_af_stg7.py` |
| `n=5` exact collapse | Non-`Sym(stg)` UNSAT | `certificates/n5_non_sym_stg.lrat.xz` + `verify_compact_af_stg7.py` |
| `n=6` exact collapse | Non-`Sym(stg)` outside `G6_orb` orbit UNSAT; 120 perms realized by `G6_orb` | `certificates/n6_non_sym_stg_orb.lrat.xz` + `CompactAFStg7.lean` (`g6Orb_stb_eq`) + `verify_compact_af_stg7.py` |
| `F_stg7_b` / `F_stg7_a` semantics | `stb = ()`, `sem = prf = [32]`, compact `stg` | `CompactAFStg7.lean` (`by decide`) + `verify_compact_af_stg7.py` |
| `S7b, S7a not in Sigma^stb(7)` | Universal 2-blocker algebraic obstruction + LRAT RUP | `CompactAFStg7.lean` (`s7b_impossible_stb_for_any_af`, `s7a_impossible_stb_for_any_af`) + `certificates/s7b_stb.lrat.xz`, `s7a_stb.lrat.xz` |
| `S7b, S7a not in Sigma^prf(7)` | Direct SAT `prf`-realizability refutation | `certificates/s7b_prf.lrat.xz`, `s7a_prf.lrat.xz` + `verify_compact_af_stg7.py` |
