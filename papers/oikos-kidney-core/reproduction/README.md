# Donor thresholds for pairwise kidney exchange on triangles and five-vertex cliques

Author: Henry Chan Jung · Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/  
Prior Zenodo release (v1.0.1): https://doi.org/10.5281/zenodo.24975688

- `paper/main.pdf` — the paper (`1.0.2`).
- `certificates/oikos_lean.log` — archived Lean 4.35.0 kernel log from v1.0.0/v1.0.1.
- `raw/oikos_run.log` — archived MILP + exhaustive run log from v1.0.0/v1.0.1.
- `verification/Kidney2_21.lean`
- `verification/mapping_kidney.md`
- `verification/verify_2_21_milp.py`
- `verification/verify_core_exhaustive.py`
- `witnesses/oikos_witness.json`

## Replay

Run from this folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_core_exhaustive.py
python3 -I -B verification/verify_2_21_milp.py
```

Archived external-dependency checks (not re-executed in minimal Python-only environments):
- `lean verification/Kidney2_21.lean` (archived in `certificates/oikos_lean.log`)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25396363
