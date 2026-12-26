# Unbounded minimal obstructions in fragmentary stemmata

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/REPORT.md`
- `raw/build_stemma_certs.py`
- `verification/FragmentaryStemmaHelly.lean`
- `verification/mapping_stemma_helly.md`
- `verification/s5_unrooted.cnf`
- `verification/s5_unrooted.drat`
- `verification/stemma_certs.json.gz`
- `verification/u4_unrooted.cnf`
- `verification/u4_unrooted.drat`
- `verification/u5_unrooted.cnf`
- `verification/u5_unrooted.drat`
- `verification/verify_stemma_helly.py`
- `witnesses/stemma_certs.json.gz`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/FragmentaryStemmaHelly.lean`
- `python3 -I -B verification/verify_stemma_helly.py`
- `lean -DwarningAsError=true verification/FragmentaryStemmaHelly.lean`
- `python3 -I -B verification/verify_stemma_helly.py`
