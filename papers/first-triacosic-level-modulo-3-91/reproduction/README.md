# The First Triacosic Level Modulo 3^91

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
- **Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.1` (22 December 2026)

## Contents
- `paper/main.pdf`: 3-page A4 manuscript (compiled from `paper/main.tex` with `paper/fig1_triacosic_3p91.pdf`).
- `verification/verify_mod26183890704263137277674192438430182020124347_triacosic.py`: Standalone, read-only, pure-stdlib Python 3.9+ verifier (zero floats, zero assertions, zero writes).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod26183890704263137277674192438430182020124347_triacosic.py
```
Expected: `rc=0`, `stderr=0B`, `PASSED=174 FAILED=0`, stdout SHA-256 `17fd9bbd17dccb5e2759aaf2988661027e336bce848a710bd860bd7c93135cde`.

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25544443
