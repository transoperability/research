# Strongly popular partitions in modified fractional hedonic games have blocks of at most three agents

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/mfhg_ceiling_proof.md`
- `proof_files/MfhgCeilingCollapse.lean`
- `verification/mapping_mfhg_ceiling.md`
- `verification/verify_mfhg_ceiling.py`
- `witnesses/mfhg_ceiling_witnesses.json`

- verification/verify_ordered_group_scope.py

## Replay

From this directory with Lean 4.35.0 and Python 3, run

    shasum -a 256 -c SHA256SUMS
    lean -DwarningAsError=true proof_files/MfhgCeilingCollapse.lean
    python3 -I -B -O verification/verify_mfhg_ceiling.py
    python3 -I -B -O verification/verify_ordered_group_scope.py

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25231369
