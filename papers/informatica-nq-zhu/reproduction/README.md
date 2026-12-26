# Nonbinary deletion-ball intersections exceeding Zhu's binary substitution

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.6`).
- `paper/main.tex` — LaTeX source (`1.0.6`).
- `certificates/zhu_nq_proof.md`
- `verification/ZhuNqBounds.lean`
- `verification/ZhuNqGeneralBounds.lean`
- `verification/mapping_zhu_nq_bounds.md`
- `verification/mapping_zhu_nq_general.md`
- `verification/verify_nq_zhu.py`
- `verification/verify_nq_zhu_v2.py`
- `verification/verify_nq_zhu_v3.py`
- `verification/verify_zhu_census.py`
- `verification/verify_zhu_n9_exact.py`
- `verification/verify_zhu_n9_exact_ext.py`
- `verification/zhu_census_q4_n8.c`
- `verification/zhu_exact_explorer.c`
- `witnesses/HISTORICAL_RELEASES.md` — archival checksums from earlier workspace layouts (provenance only, not active release files)
- `witnesses/zhu_exact_out.txt`

## Replay

Run from this folder:

- Verify active bundle checksums (single root manifest, 21/21 files):
  `sha256sum -c SHA256SUMS`
- Lean 4 kernel checks:
  `lean verification/ZhuNqBounds.lean`
  `lean verification/ZhuNqGeneralBounds.lean`
- Dual-mode Python verifiers (`-I -B` and `-I -B -O` yield identical output):
  `python3 -I -B verification/verify_nq_zhu_v3.py`
  `python3 -I -B verification/verify_zhu_census.py`
  `python3 -I -B verification/verify_zhu_n9_exact.py`
  `python3 -I -B verification/verify_zhu_n9_exact_ext.py`

Concept record (all versions): https://doi.org/10.5281/zenodo.24706677

Earlier published versions: 1.0.5 (https://doi.org/10.5281/zenodo.25552214), 1.0.4 (https://doi.org/10.5281/zenodo.25548239), 1.0.3 (https://doi.org/10.5281/zenodo.25290676).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602700
