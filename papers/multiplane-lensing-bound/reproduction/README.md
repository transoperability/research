# A two-state transfer matrix for tridiagonal matching in multiplane point-mass lensing

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326 · https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper.
- `raw/REPORT.md`
- `verification/MultiplaneLensingBound.lean`
- `verification/REPLAY_LOG_20261203.txt`
- `verification/lean_scope.md`
- `verification/verify_multiplane_lensing_20261203.py`
- `witnesses/multiplane_lensing_certificates.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/MultiplaneLensingBound.lean`
- `/usr/bin/python3 -I -B verification/verify_multiplane_lensing_20261203.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25232722
