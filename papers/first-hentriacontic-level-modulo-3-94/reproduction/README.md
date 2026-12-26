# First Hentriacontic Level Modulo 3^94 (Version 1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Date: 22 December 2026

## Contents
- `paper/main.tex` — LaTeX source (3 pages A4)
- `paper/main.pdf` — Compiled PDF
- `paper/fig1_hentriacontic_3p94.pdf` — 4-panel valuation profile figure
- `paper/generate_fig.py` — Figure generation script
- `verification/verify_mod706965049015104706497203195837614914543357369_hentriacontic.py` — Read-only pure-stdlib exact verifier (90 checks)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
Run the standalone verifier in dual deterministic mode:
```bash
python3 -I -B verification/verify_mod706965049015104706497203195837614914543357369_hentriacontic.py
python3 -I -B -O verification/verify_mod706965049015104706497203195837614914543357369_hentriacontic.py
```
Expected: `PASSED=90 FAILED=0`, `VERIFY_STATUS=PASS`, identical stdout SHA-256 `c8edfac869b33a6842f4bb2e304c2c5a1ab6c1c11d75d181fada9d8c7f132201`.
Negative controls: pass `--mutate 1`, `--mutate 2`, or `--mutate 3` (all exit with code 1).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509041
