# Verification Mapping — `COMPACT_AF_SEC62_N9_FULL`

| Claim | Formal / Exhaustive Artifact | Independent Check |
| :--- | :--- | :--- |
| `C1` (General Lean 4 Reductions: `pLexLeader_exists`, `one_blocker_not_stg`, `w1_notA_realizable_stb`, `stg_empty_stb_of_nonstb`, `stg_dom_exists_of_cf`, `cubeTree_exhaustive`) | `proof_files/CompactAFSec62N9Full.lean` (`Init` only, `0 sorryAx`) | `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9Full.lean` -> exit `0` |
| `C2` (Conditional order-nine closure: `S` in `Sigma^prf_CAF(9) ∩ Sigma^stg_CAF(9)` with a compact preferred realization having a stable extension lies in `Sigma^stb_CAF(9)`; unconditional equality not claimed) | `proof_files/CompactAFSec62N9Full.lean`, `witnesses/sec62_n9_asym_orbits.json.xz` (`5,553` reduced candidates), `raw/*.lrat.xz` + `raw/manifest.json` (1,605 refutations) | `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B verification/verify_compact_af_sec62_n9_full.py` -> `SEC62_N9_FULL_VERIFIED orbits=5553 lrat_proofs=1605 lrat_steps=19190611 negctrl=4/4` |
| `C4` (Three explicit order-9 `prf`-compact witnesses `fam9T5/T4/T2` outside `Sigma^stg_CAF(9)` and `Sigma^stb_CAF(9)`) | `proof_files/CompactAFSec62N9Full.lean` (`fam9T5`, `fam9T4`, `fam9T2`, `one_blocker_not_stb`, `one_blocker_not_stg`) | `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9Full.lean` -> exit `0` |

STATUS: COMPLETE

Note: conditional scope; the refutation inputs are stored outside the archive.
