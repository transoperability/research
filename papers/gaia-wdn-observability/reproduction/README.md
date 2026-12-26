# Four sensors suffice and are necessary for two-pattern definite-entry colorability on Hanoi

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Version: 1.0.4 (16 December 2026; base published v1.0.3: doi:10.5281/zenodo.24977128)

## Contents

- `paper/main.pdf` — compiled paper (18 pages, Version 1.0.4).
- `paper/main.tex` — LaTeX source.
- `certificates/hanoi_cakelpr.log`
- `certificates/hanoi_k3.cnf`
- `inputs/KIOS_Anytown.inp`
- `inputs/KIOS_Hanoi.inp`
- `inputs/KIOS_L-TOWN.inp`
- `inputs/KIOS_Net3.inp`
- `inputs/anytown-3.inp`
- `inputs/d-town.inp`
- `inputs/hanoi-3.inp`
- `inputs/mod_anytown-3.inp`
- `inputs/net3-bio.inp`
- `inputs/st-net3-3.inp`
- `raw/cnf_regeneration.log`
- `raw/dtown_solver_v2.log`
- `raw/gaia_solver.log`
- `raw/lean_witness_replay.log`
- `verification/AnyTownBTree.lean`
- `verification/DTownBTree.lean`
- `verification/HanoiBTree.lean`
- `verification/LTownFast.lean`
- `verification/Net3BTree.lean`
- `verification/check_gaia_witnesses_v2.py`
- `verification/mapping_gaia.md`
- `verification/mapping_gaia_v2.md`
- `verification/verify_min_placement_count.py`
- `verification/verify_wdn_exact.py`
- `witnesses/AnyTown_witness.json`
- `witnesses/DTown_witness.json`
- `witnesses/Hanoi_full_rank_witness.json`
- `witnesses/Hanoi_witness.json`
- `witnesses/LTown_witness.json`
- `witnesses/Net3_witness.json`

Note: Historical external-solver generator scripts (`wdn_sat_cert.py`, `wdn_verify_all.py`, `verify_all_lean.py`), the superseded `check_gaia_witnesses.py`, and the large historical DRAT/LRAT/tamper proof files (`hanoi_k3.drat`, `hanoi_k3.lrat`, `tamper_del.cnf`, `tamper_trunc.lrat`) remain archived in the published base v1.0.3 Zenodo deposit (`doi:10.5281/zenodo.24977128`). This 1.0.4 replay bundle ships exclusively portable, standard-library, read-only Python verifiers.

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS` (or `shasum -a 256 -c SHA256SUMS`)
- `python3 -I -B verification/check_gaia_witnesses_v2.py`
- `python3 -I -B verification/verify_wdn_exact.py`
- `python3 -I -B verification/verify_min_placement_count.py`
- `cake_lpr certificates/hanoi_k3.cnf <hanoi_k3.lrat from base v1.0.3>` (requires `cake_lpr`)
- `lean verification/HanoiBTree.lean` (requires Lean 4)
- `lean verification/DTownBTree.lean` (requires Lean 4)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25394244
