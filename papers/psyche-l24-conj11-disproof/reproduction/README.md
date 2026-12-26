# Open convexity of the six-neuron L24 extensions and counterexamples to Jeffs' conjecture

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/ADDENDUM_NOWHEELS.md`
- `certificates/REPORT.md`
- `raw/L24NeuralCodesSoundness.lean`
- `raw/__pycache__/build_certs.cpython-312.pyc`
- `raw/build_certs.py`
- `raw/mapping_psyche_l24_r2.md`
- `raw/verify_empty_spokerim_r2.py`
- `raw/verify_psyche_l24_r2.py`
- `verification/L24NeuralCodesSoundness.lean`
- `verification/mapping_psyche_l24.md`
- `verification/mapping_psyche_l24_r2.md`
- `verification/psyche_l24_certs.json.gz`
- `verification/verify_empty_spokerim.py`
- `verification/verify_empty_spokerim_r2.py`
- `verification/verify_psyche_l24.py`
- `verification/verify_psyche_l24_r2.py`
- `witnesses/psyche_l24_certs.json.gz`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/L24NeuralCodesSoundness.lean`
- `/usr/bin/python3 -I -B verification/verify_psyche_l24_r2.py`
- `/usr/bin/python3 -I -B verification/verify_empty_spokerim_r2.py`
