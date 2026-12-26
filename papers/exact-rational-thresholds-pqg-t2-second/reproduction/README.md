# Exact Rational Thresholds for PQG + T2 Second-Order Perturbation Exactness on Hastings's Excitation Set

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- Version: 1.0.0 (2026-12-17)
- Status: EXTERNAL_RELEASE: HOLD

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled PDF
- `verification/verify_nakata_t2_threshold.py`: Pure stdlib Python verifier (1,017 checks, 243/19, 13, -4/247, -11/11875)
- `verification/verify_nakata_e4star_2925_5zero.py`: Pure stdlib Python verifier (670 checks, e4* = 29/25, `--negative-control` CLI)
- `verification/verify_nakata_t2_threshold.c`: Integer ISO C99 reference checker
- `formal/NakataT2Threshold.lean`, `formal/NakataT2ThresholdE4Star2925.lean`: Formal proof scripts
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Quick Replay
```bash
python3 -I -B verification/verify_nakata_t2_threshold.py
python3 -I -B verification/verify_nakata_e4star_2925_5zero.py
python3 -I -B verification/verify_nakata_e4star_2925_5zero.py --negative-control
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25340839
