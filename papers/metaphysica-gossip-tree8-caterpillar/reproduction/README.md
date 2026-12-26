# Depth-two gossip schedules for all 23 eight-vertex trees

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.6`, 24 December 2026).
- `certificates/COMPANION_MANIFEST.txt` — exact byte sizes and SHA-256 digests for the six large SAT/DRAT certificate files distributed in the companion certificate archive (`5905509` bytes, SHA-256 `0a662ecd074e8a1235bd97706bd63713e539c8470d32b7ca0d3b638e3ed1f08c`).
  - `certificates/tree8_09_d2_L19.cnf` / `.drat`
  - `certificates/tree8_16_d2_L19.cnf` / `.drat`
  - `certificates/tree8_19_d2_L19.cnf` / `.drat`
- `verification/solve_tree8_all23.py` — validates in-memory `encode_compact` CNF digests against `certificates/COMPANION_MANIFEST.txt` (and checks byte-exact equality on disk when the companion archive is unpacked into `certificates/`).
- `verification/verify_tree8_all23.py`
- `witnesses/tree8_all23.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_tree8_all23.py`
- `python3 -I -B -O verification/verify_tree8_all23.py`
- `python3 -I -B verification/solve_tree8_all23.py`
- `python3 -I -B -O verification/solve_tree8_all23.py`

Prior published records:
- Concept DOI: https://doi.org/10.5281/zenodo.24705601
- Version 1.0.5: https://doi.org/10.5281/zenodo.25552147
- Version 1.0.4: https://doi.org/10.5281/zenodo.25548156

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602641
