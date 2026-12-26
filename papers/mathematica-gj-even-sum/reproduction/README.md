# Resolving boards for three complete graphs — Research note

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: metric dimension, Cartesian products, resolving sets, B2AGI, Transoperability

- `paper/main.pdf` — the paper (v1.0.4).
- `paper/main.tex` — LaTeX source.
- `certificates/EVEN_22_ARCHIVED_REPLAY.json`
- `raw/boundary_v02.json`
- `verification/GJ_EVEN_REPLAY_v1.1.zip`
- `verification/verify_local_to_global_v1.py` — self-contained integer-only verifier checking all 9 provisional M=2 configurations, 41 leaves (39 local collisions avoiding open fresh-path leaves and unassigned r-rows; 2 singleton-forcing splits), and the 8-row obstruction board. Full-board colour exhaustion for the 39 direct leaves is not certified by this script.
- `verification/check_review_scope_20261130.py` — reproduces the four sum-22 totals (360, 378, 384, 392) and the three witness-persistence controls.
- `verification/audit_inputs/` — archived JSON inputs for prior-version checks.
- Prior-version check scripts retained for archival replay:
  - `verification/check_boundary_v02.py`
  - `verification/check_exception_v01.py`
  - `verification/check_one_missing_v02.py`
  - `verification/check_projection_v01.py`
  - `verification/check_three_missing_replay_v02.py`
  - `verification/check_triple_v01.py`
  - `verification/check_v07_table_scores.py`
  - `verification/verify_local_certificates_v01.py`

## Replay

Run from this folder:

- `python3 -B verification/check_review_scope_20261130.py`
- `python3 -I -B verification/verify_local_to_global_v1.py`
- `python3 -I -B -O verification/verify_local_to_global_v1.py`

The other 8 scripts listed above under `verification/` are retained for prior-version archival replay.

Concept DOI: https://doi.org/10.5281/zenodo.24706300  
Prior version (1.0.3): https://doi.org/10.5281/zenodo.25535122

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628118
