# Mondrian rectangle recipes of defect at most 15 for the square of side 67

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/PRESEAL.sha256`
- `inputs/a276523_2.txt`
- `verification/MONDRIAN_M67_REPLAY_v1.1.zip`
- `verification/count_recipes.c`
- `verification/pack_mondrian.c`
- `verification/pack_mondrian_manifest.c`
- `verification/test_highs_mondrian.py`
- `verification/verify_mondrian.py`
- `verification/verify_side9_exact.py`
- `witnesses/SHA256SUMS`
- `witnesses/skyline_manifest_400_1120.tsv`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_mondrian.py`
- `python3 -I -B -O verification/verify_mondrian.py`
- `python3 -I -B -O verification/verify_mondrian.py`
- `python3 -I -B -O verification/verify_side9_exact.py`
