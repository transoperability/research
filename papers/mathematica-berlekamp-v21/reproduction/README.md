# The Gale–Berlekamp bound G137 at most 1609 and a conditional uniform bound below 1.00451

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `proof_files/mapping_berlekamp_v21.md`
- `verification/BerlekampConstant_v20.lean`
- `verification/BerlekampConstant_v21.lean`
- `verification/hadamard_helpers.py`
- `verification/verify_berlekamp_v21.py`
- `verification/verify_dense_tail.py`
- `witnesses/hadamard_668_716_bits.json.gz`
- `witnesses/n137_farkas_1609.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/BerlekampConstant_v21.lean`
- `/usr/bin/python3 -I -B -O verification/verify_berlekamp_v21.py`
- `lean -DwarningAsError=true verification/BerlekampConstant_v21.lean`
- `/usr/bin/python3 -I -B -O verification/verify_dense_tail.py`
- `lean -DwarningAsError=true verification/BerlekampConstant_v21.lean`
- `/usr/bin/python3 -I -B -O verification/verify_berlekamp_v21.py`
- `lean -DwarningAsError=true verification/BerlekampConstant_v20.lean`

- `verification/verify_n137_role_separation_v2.py` — pure-integer verifier separating the order-140 truncation, Farkas certificate, forced-column exclusion, and non-optimality boundary.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25422050
