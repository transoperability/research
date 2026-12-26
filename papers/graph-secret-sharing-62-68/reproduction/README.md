# Exact Information Ratios for Two Seven-Vertex Graph Access Structures

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `GIANTS.md`
- `certificates/GraphEntropyDual.lean`
- `verification/VERIFY.log`
- `verification/certificates.json`
- `verification/verify.py`

## Replay

Run from this folder:

- `python3 -I -B verification/verify.py`
- `lean -DwarningAsError=true certificates/GraphEntropyDual.lean`
- `python3 -I -B verification/verify.py`
