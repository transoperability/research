# Mapping: Lean 4 & Pure-Python Verification — `MFHG_CEILING_COLLAPSE`

STATUS: COMPLETE

| Claim | Artifact / Theorem | Verification Command |
| :--- | :--- | :--- |
| `C1` (Exact Bipartition Sum Identity & Universal `\|C\| <= 3` Ceiling over arbitrary `OrderedAbGroup α` / `ℝ`, all `n >= 4`) | `MfhgCeiling.grandBipartMargin_sum_invariant`, `MfhgCeiling.no_grand_sp_ge_4`, `MfhgCeiling.induced_block_ceiling_le_3`, `MfhgCeiling.int_no_grand_sp_ge_4` | `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/MfhgCeilingCollapse.lean` + `/usr/bin/python3 -I -B -O verification/verify_mfhg_ceiling.py` |
| `C2` (Symmetric 3-Agent Uniformity & Exact Collapse of `sym {0,1}` / `sym {-1,0,+1}` MFHG + `O(n^3)` self-reduction) | `MfhgCeiling.sym3_grand_sp_iff_uniform_pos`, `certificates/mfhg_ceiling_proof.md` (§3–§5), `verification/verify_mfhg_ceiling.py` (`1,255` `sym01` + `759` `sym_signed`) | `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/MfhgCeilingCollapse.lean` + `/usr/bin/python3 -I -B -O verification/verify_mfhg_ceiling.py` |
| `C3` (Directed `{0,1}` finite structural census `n=3, 4`: `3` grand-SP triples & `2,223/4,096` `max_block=3` SP digraphs) | `witnesses/mfhg_ceiling_witnesses.json`, `verification/verify_mfhg_ceiling.py` | `/usr/bin/python3 -I -B -O verification/verify_mfhg_ceiling.py` |
| `C4` (Complexity of Directed `{0,1}` / Directed Signed MFHG Strong Popularity for `\|C\| <= 3`) | `claim_ledger.json` (`C4`) | Explicitly isolated OPEN frontier |
