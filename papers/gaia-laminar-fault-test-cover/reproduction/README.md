# Sharp branch and trunk bounds for fault-tolerant test covers on upstream trees

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT

- `paper/main.pdf` — the paper (`1.0.2`, 15 pages).
- `paper/main.tex` — LaTeX source.
- `certificates/gaia_laminar_proof.md`
- `proof_files/LaminarFaultTestCover.lean`
- `verification/__pycache__/verify_gaia_laminar_v1.cpython-314.pyc`
- `verification/verify_gaia_laminar_v1.py`
- `verification/verify_capacitated_star.py` — 5-ZERO pure-integer verifier for Theorem 2 and Corollary 1 (`1,676` sorted vectors, `806` joint-trunk checks).
- `witnesses/gaia_laminar_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_capacitated_star.py`
- `python3 -I -B -O verification/verify_capacitated_star.py`
- Archived baseline replay (original environment):
  - `lean proof_files/LaminarFaultTestCover.lean`
  - `python3 -I verification/verify_gaia_laminar_v1.py --all`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25245459
