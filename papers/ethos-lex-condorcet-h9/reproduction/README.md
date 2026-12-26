# A peak-pit Condorcet domain with 492 orders and the five-alternative abundance census

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Institutional URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.3 (base published record: https://doi.org/10.5281/zenodo.24978506)

## Contents

- `paper/main.pdf` — compiled paper (13 pages).
- `paper/main.tex` — LaTeX source.
- `verification/verify_condorcet_h9.py` — current baseline witness, Fishburn, and k=4 census verifier.
- `verification/verify_projection_census_h9.py` — current standalone exact-integer verifier for projection-vs-inherited subset counts on `R_9` (492) and `R_460` (460), the full 15,720-assignment five-alternative projection cross-tabulation, and the six-alternative pure projection-drop witness `R_6^drop`.
- `verification/branch_h9.c`, `verification/cd_h9.c`, `verification/pilot_nonabundant_h9.c`, `verification/pilot_scale_h9.c`, `verification/sa_h9.c` — C census and search sources.
- `verification/CONDORCET_H9_REPLAY_v1.1.zip` — preserved historical v1.1 replay snapshot (self-contained with its own internal `SHA256SUMS`, 11/11 OK).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS` — release metadata and root integrity manifest covering all 14 non-manifest files.

## Replay

Run from this archive root directory:

- `sha256sum -c SHA256SUMS`
- `python3 -I -B verification/verify_condorcet_h9.py`
- `python3 -I -B -O verification/verify_condorcet_h9.py`
- `python3 -I -B verification/verify_projection_census_h9.py`
- `python3 -I -B -O verification/verify_projection_census_h9.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643358
