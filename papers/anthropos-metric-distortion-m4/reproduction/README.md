# Uniform two-candidate lotteries in four-candidate elections: a 29/10 distortion bound under the one-third plurality cap

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/m4_distortion_proof.md`
- `inputs/DISCOVERY.md`
- `inputs/GIANTS.md`
- `inputs/PREDICTIONS.md`
- `proof_files/M4Distortion.lean`
- `raw/m4_gamma29_all4_cores.json.xz`
- `raw/m4_gamma29_all4_farkas.lrat.xz`
- `verification/mapping_m4_distortion.md`
- `verification/verify_m4_distortion.py`
- `witnesses/m4_witnesses.json`

## Replay

Run from this folder:

- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_m4_distortion.py`
- `test -f certificates/m4_distortion_proof.md && echo CERT_DOC_OK`
- `$HOME/.elan/bin/lean -DwarningAsError=true proof_files/M4Distortion.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_m4_distortion.py`
- `$HOME/.elan/bin/lean -DwarningAsError=true proof_files/M4Distortion.lean`
- `test -f certificates/m4_distortion_proof.md && echo CERT_DOC_OK`
