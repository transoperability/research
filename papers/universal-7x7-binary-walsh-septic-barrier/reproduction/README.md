# SELF-24902505-H11 (v1.0.0)

**Title:** Exact Rank-4 Binary Septic Barrier and Pure-Integer $S_5$ Quinary Walsh Witnesses

## Contents
- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled 3-page PDF manuscript.
- `evidence/verify.py` — Pure-integer AST-compliant standalone verifier (`python3 -I -B` and `python3 -I -B -O`).
- `RUN_RECORD.md` — Verification and build ledger.
- `CHANGELOG.md` — Release history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all release files.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421687
