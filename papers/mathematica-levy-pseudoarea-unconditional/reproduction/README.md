# An unrestricted pseudo-area upper bound and a noncyclic pentagon (1.0.3)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Project URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Published baseline (v1.0.2): https://doi.org/10.5281/zenodo.24981555.

- `paper/main.pdf` — the paper.
- `paper/main.tex` — LaTeX source.
- `inputs/REPORT.md`
- `inputs/TARGET_NOTE.md`
- `verification/verify_levy_pseudoarea_20261202.py` — baseline verifier (30 checks).
- `verification/verify_perturbation_and_family_v1.py` — open-neighborhood stability and infinite integer family verifier (21 checks).
- `witnesses/levy_witnesses_20261202.json`

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS`
- `python3 -I -B verification/verify_levy_pseudoarea_20261202.py`
- `python3 -I -B verification/verify_perturbation_and_family_v1.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25228363
