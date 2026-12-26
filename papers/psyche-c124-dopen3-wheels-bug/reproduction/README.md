# Wire wheels in 31 entries of the six-neuron code tables

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/REPORT.md`
- `verification/PsycheDopen3Soundness.lean`
- `verification/mapping_psyche_dopen3.md`
- `verification/psyche_dopen3_wheels_certs.json.gz`
- `verification/verify_psyche_dopen3.py`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/PsycheDopen3Soundness.lean`
- `/usr/bin/python3 -I -B -O verification/verify_psyche_dopen3.py`
- `lean -DwarningAsError=true verification/PsycheDopen3Soundness.lean`
- `/usr/bin/python3 -I -B -O verification/verify_psyche_dopen3.py`
