# Universal 7x7 Binary Walsh Septic Barrier in F2-4 and Pure-Z S5 Spectral Releases across F5-2, F5-3, and F5-4 (v1.0.1)

## Contents
- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled PDF manuscript.
- `evidence/verify.py` — Pure-integer standalone verifier (`python3 -I -B` and `python3 -I -B -O`).
- `RUN_RECORD.md` — Verification and build ledger.
- `CHANGELOG.md` — Release history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all release files.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B -W error evidence/verify.py
python3 -I -B -O -W error evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421687
Concept record: https://doi.org/10.5281/zenodo.25421686

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25860380
