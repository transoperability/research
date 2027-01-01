# Mapping: Lean 4 & Pure-Python Verification — `MFHG_DIR01_ORIENTED_COLLAPSE`

STATUS: COMPLETE

- `verification/Dir01OrientedCollapse.lean` (`Lean 4.35.0`, `Init`-only, `0 sorryAx`, `-DwarningAsError=true`) proves all universal local deviation inequalities (`singleton_c3_out_tie/in_win`, `singleton_d2_*_tie`, `singleton_k3_*_tie`, `c3_d2_*_tie`, `c3_k3_out_tie`, `d2_*_k2_tie`, `d2_pair_apex_tie`) and arbitrary-$m \ge 2$ `grand_coalition_sink_necessity`.
- `verification/verify_dir01_oriented.py` (`Python 3.9.6`, `-I -B -O`) exhaustively checks all `4,096` `n = 4` `dir01` digraphs, all `59,049` `n = 5` oriented digraphs, all `256` `n = 4` `D2+D2` and `729` `n = 5` `C3+D2` cross-arc patterns, plus `3/3 positive_check` and `5/5 boundary_check` witnesses in `witnesses/oriented_witnesses.json`.

| Claim | Artifact / Theorem | Verification Command |
| :--- | :--- | :--- |
| `C1` (Universal cross-block & sink collapse) | `Dir01Oriented.{singleton_c3_in_win, c3_d2_mutual_attack_tie, d2_pair_apex_tie, grand_coalition_sink_necessity}` | `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/Dir01OrientedCollapse.lean` |
| `C2` (`n=4, 5` exhaustive & `n=6` witnesses) | `verification/verify_dir01_oriented.py`, `witnesses/oriented_witnesses.json` | `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_dir01_oriented.py` |
| `C3` (Oriented / `dir01` complexity) | `claim_ledger.json` (`C3`) | Separated OPEN residual |
