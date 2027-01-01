# Self-Balancing Collision-Gambler CFTP: Polynomial Exact Probability Powering and Spike-Plus-Dust Obstruction

Version: 1.0.4 (January 1, 2027)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
License: CC-BY-4.0
Concept DOI: 10.5281/zenodo.25822232 (prior versions: v1.0.2 `10.5281/zenodo.25849262`, v1.0.1 `10.5281/zenodo.25830448`, v1.0.0 `10.5281/zenodo.25822233`)

## Contents
- `main.pdf` — 3-page A4 manuscript (129080 bytes, SHA-256: `e40ff7c8141ebf17b5ab50443da8548cbe8750ed99c9bc3359d7556553e6691f`)
- `main.tex` — LaTeX source (SHA-256: `e4b4071b1b638f8fa8ee525ceb675813e0644fbaed20244d1983d6b33a7b083a`)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — summary of changes in version 1.0.4
- `verify_polynomial_powering.py` — standalone exact integer/rational verifier (standard library `sys` only, SHA-256: `2984c3519f90cff5bd5822e93d4c5748d8261c8f1ed037458570c545220ea364`)
- `RUN_RECORD.txt` — exact stdout and dual-mode verification record
- `SHA256SUMS` — SHA-256 checksums for all files

## Reproduction
Run from this folder with no arguments:

```bash
python3 -I -S -B verify_polynomial_powering.py
python3 -I -B -O verify_polynomial_powering.py
sha256sum -c SHA256SUMS
```

Both Python invocations exit with code `0` and emit byte-identical stdout:
SHA-256 `4262fe5f7cfcf96bda5200e0c5b733be270495e8885b82c3bcef046e569e17df` (`ALL_CHECKS_PASS=1`).
Negative controls `--negative 1` through `--negative 4` exit with code `1`; invalid arguments exit with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865788
