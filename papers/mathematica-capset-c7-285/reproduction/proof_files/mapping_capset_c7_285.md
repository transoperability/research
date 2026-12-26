# Proof Mapping — `CAPSET_C7_285` (`c_7 <= 285`)

STATUS: COMPLETE

| Mathematical Component | Python Verification (`verify_capset_c7_285.py`) | Lean 4 `Init` (`CapsetC7_285.lean`) |
|---|---|---|
| `CAP56 -> cap112` only `{(22,45,45):56, (36,36,40):308}`, `112` singletons, `6216` pairs | `[CHECK-1]` | External finite geometry verified in Python |
| Parseval 2nd/3rd moment & Theorem-D identity | `[CHECK-2]` | `f2_nonneg`, `schur_sum_f2_f3_ordered` |
| `AG(7,3)` `s=286` integer hull separation (`234 -> S_10`) | `[CHECK-3]` | `ag7_s286_hull_separation` (`0` axioms) |
| List-sum dual inequality across `D_45` and `D_40` | `[CHECK-4]` | `moment_dual_upper_bound` (`[propext, Classical.choice, Quot.sound]`) |
| Universal integer certificate `(1000,-918,-17,-75,-1)` kills all `10` triples in `S_10` | `[CHECK-4]` | `universal_cert_285_kills_all_10_triples` (`0` axioms) |
| Positive (`s=285`) & Negative (`no-112u`, `c6=113`, suboptimal cert) controls | `[CHECK-5]` | N/A |

- No remaining proof obligations within stated scope (`c_5=45`, Potechin 2008 `112`-cap uniqueness, `111=112-1`, Thackeray `arXiv:2206.09804` Thm 3.9 for `A=110`).
