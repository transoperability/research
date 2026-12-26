# The Century Level Modulo $3^{100}$ (v1.0.1)

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
**Web:** [https://www.transoperability.com/](https://www.transoperability.com/) · [https://www.transoperability.org/](https://www.transoperability.org/)  
**Concept DOI:** `10.5281/zenodo.25542115` · **Prior release (v1.0.0):** `10.5281/zenodo.25542116`  
**Date:** December 24, 2026

## Verification

Run the standalone pure-stdlib Python verifier (requires Python 3.9+ / 3.12+):

```bash
python3 -I -B verification/verify_mod515377520732011331036461129765621272702107522001_dotriacontic.py
python3 -I -B -O verification/verify_mod515377520732011331036461129765621272702107522001_dotriacontic.py
```

Expected output:

- `PASSED=80 FAILED=0`
- `VERIFY_STATUS=PASS`
- Byte-for-byte identical stdout between `-I -B` and `-I -B -O` (SHA-256: `2a7b2d503be16413f3d5f3dfecf2b1a77a1a8b8cd0538249e3f855e806fe9758`)
- Negative controls: `--mutate 1`, `--mutate 2`, `--mutate 3`, and `--negative` exit with status `1`
- Invalid CLI arguments (e.g., `--bogus`) exit with status `2`

## Contents

- `paper/main.tex` — LaTeX source (Version 1.0.1)
- `paper/main.pdf` — Compiled PDF (A4, 5 pages)
- `paper/fig1_dotriacontic_3p100.pdf` — Exact $3$-adic valuation profile figure
- `paper/generate_fig.py` — Figure generation script
- `verification/verify_mod515377520732011331036461129765621272702107522001_dotriacontic.py` — Standalone exact verifier
- `CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612378
