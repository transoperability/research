# Dichromatic Decycling Ceilings, the Half-Rate Linear Corridor, and Exact Linear Collapse of Tournaments for Asymmetric-Kernel Non-Contingency

Version: `1.0.0`

## Contents
- `paper/main.tex` — LaTeX source of the manuscript
- `paper/main.pdf` — Compiled PDF (byte-identical to standalone PDF)
- `verification/verify_dichromatic_tournaments.py` — Standalone exact-integer Python verifier with built-in AST self-audit
- `CITATION.cff` — Citation metadata
- `RUN_RECORD.md` — Cleanroom verification record
- `SHA256SUMS` — SHA-256 checksum manifest

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_dichromatic_tournaments.py
python3 -I -B -O verification/verify_dichromatic_tournaments.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25313715
