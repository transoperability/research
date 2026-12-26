# Minimum coupling windows for polarization transfer in three, four and five equivalent spins

DOI 10.5281/zenodo.25224398

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 15, 2026  
**Version:** `1.0.0`

## Contents
- `paper/main.tex` — LaTeX source of the manuscript
- `paper/main.pdf` — Compiled PDF manuscript
- `verification/verify.py` — Pure Python 3.9+ stdlib exact $\mathbb{Q}(\sqrt{2}, \sqrt{3})[i]$ symbolic verifier (`0 float`, `0 assert`, `0 ast.Div`, `0 eval/exec`, 9/9 checks)
- `PAPER_METADATA.json` — Machine-readable publication metadata
- `SHA256SUMS` — Cryptographic checksums for all other files in this directory tree

## Reproducing Verification
```bash
python3 -I -B verification/verify.py
python3 -O verification/verify.py
```
Both modes must exit with status `0` and produce identical output (`9/9 CHECKS PASSED`, `AST_AUDIT: ... -> CLEAN`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25224398
