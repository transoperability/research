# Vanishing cycle-row entries in the all-positive four-cycle of Stone's conjecture

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (version `1.0.6`).
- `verification/StoneM4AllN.lean` — preserved byte-for-byte from `1.0.1` (not re-executed in Python-only sandbox).
- `verification/lean_scope.md`
- `verification/verify_stone_m4.py` — baseline rational verifier (`16/16 PASS`).
- `verification/verify_stone_m4_exact_v2.py` — pure-integer verifier for signed 4-cycle dichotomy and higher even cycles (`28/28 PASS`).
- `verification/verify_stone_m4_3x3_v3.py` — pure-integer verifier for 3x3 principal-minor annihilation and full 80 signed outside-row classification (`27/27 PASS`).
- `verification/verify_stone_m4_all_minors_v4.py` — pure-integer verifier for Schur diagonal forcing (`d = M^alpha_{k,k} = 0`), exact 4x4 minor identities, and full 44-to-0 five-by-five single-index collapse (`31/31 PASS`).
- `witnesses/stone_m4_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_stone_m4.py`
- `python3 -I -B verification/verify_stone_m4_exact_v2.py`
- `python3 -I -B verification/verify_stone_m4_3x3_v3.py`
- `python3 -I -B verification/verify_stone_m4_all_minors_v4.py`
- `sh -c 'out=$("$HOME/.elan/bin/lean" -DwarningAsError=true verification/StoneM4AllN.lean 2>&1); rc=$?; n=$(printf "%s" "$out" | grep -c sorry); printf "rc=%d, %s sorry\n" "$rc" "$n"; [ "$rc" -eq 0 ] && [ -z "$out" ]'`

- `verification/verify_stone_m4_v5.py`: pure-integer dual-mode verifier for 4x4 vs 5x5 minimal-order separation (`44 -> 8` vs `44 -> 28`), explicit 5x5 separation witnesses, and 6x6 two-index Schur coupling identities (`STONE_M4_V5_PASS checks=16 fails=0`).
- `python3 -I -B verification/verify_stone_m4_v6.py`
- `verification/verify_stone_m4_v6.py`: pure-integer dual-mode verifier for the 6x6 two-index directional coupling theorem (`STONE_M4_V6_PASS checks=149 fails=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25311928
