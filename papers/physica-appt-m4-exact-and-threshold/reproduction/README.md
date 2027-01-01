# The purity threshold for absolutely PPT spectra in local dimension four is 14

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper.
- `certificates/appt_m4_proof.md`
- `proof_files/ApptM4ExactTheory.lean`
- `verification/mapping_appt_m4.md`
- `verification/verify_appt_m4_exact.py`

## Replay

Run from this folder:

- `shasum -a 256 -c SHA256SUMS` (or `sha256sum -c SHA256SUMS`)
- `$HOME/.elan/bin/lean -DwarningAsError=true proof_files/ApptM4ExactTheory.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B verification/verify_appt_m4_exact.py`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_appt_m4_exact.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25233763
