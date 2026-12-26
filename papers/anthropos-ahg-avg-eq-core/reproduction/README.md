# Empty strict and ordinary cores on friendship cycles under average equal treatment

Author: Henry Chan Jung · Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326
Project URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.24763403
Previous version (v1.0.6): https://doi.org/10.5281/zenodo.25638731
Baseline Zenodo Record (v1.0.2): https://doi.org/10.5281/zenodo.24984697
Version: 1.0.7

- `paper/main.pdf` — the paper (including Theorem 5 all-order cycle classification, Theorem 6 all 2-regular graphs, Corollary 7 isolated-player thresholds, and Proposition 8 single-chord stabilization).
- `certificates/ahg_avg_eq_proof.md`
- `proof_files/AhgAvgEqCycles.lean`
- `raw/n8_12346_witnesses.txt.xz`
- `verification/mapping_ahg_avg_eq.md`
- `verification/verify_ahg_avg_eq_core.py`
- `verification/verify_all_cycles_strict_core.py`
- `verification/verify_2regular_and_chorded_20261214.py`
- `witnesses/ahg_avg_eq_witnesses.json`

## Replay

Run from this folder:

- `shasum -a 256 -c SHA256SUMS`
- `lean -DwarningAsError=true proof_files/AhgAvgEqCycles.lean` (requires Lean 4.35.0; unchanged from 1.0.2)
- `python3 -I -B verification/verify_ahg_avg_eq_core.py`
- `python3 -I -B verification/verify_all_cycles_strict_core.py`
- `python3 -I -B verification/verify_2regular_and_chorded_20261214.py`

Post-release review update (1.0.7): closed proof-text precision gaps in Theorem 5 (`k=3,4,5` cases), quantified six-model utility shifts in Corollary 2, aligned README/CHANGELOG/RUN_RECORD/CITATION metadata, and updated the verification map.

Concept DOI: https://doi.org/10.5281/zenodo.24763403 · Previous version (v1.0.6): https://doi.org/10.5281/zenodo.25638731

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25642882
