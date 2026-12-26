# Full-Rank Rigidity and Cut-Cone Characterization of Flat Coordinate Projection Volumes

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)

## Contents

- `main.pdf` — Compiled 11-page US Letter manuscript (420,363 bytes, SHA-256: `b89487e0acb6e97b789dff70bb6e0889d4ffd2fdfe7a002dfd4ff1c6361f23b3`).
- `main.tex` — LaTeX source (`pdflatex`, 3 passes, 0 warnings, 0 overfull boxes).
- `scripts/verify_flat_projection_rigidity.py` — Standalone standard-library Python exact-rational verifier (`fractions.Fraction`, zero floats, zero `assert`).
- `RUN_RECORD.txt` — Exact build metadata and dual-mode verification transcript.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS.txt` — SHA-256 checksums for all archived files.

## Reproduction

```bash
python3 -I -B scripts/verify_flat_projection_rigidity.py
python3 -I -B -O scripts/verify_flat_projection_rigidity.py
python3 -I -B scripts/verify_flat_projection_rigidity.py --negative  # exits with code 2
```

## Build Record

- Tool: `pdflatex` (`pdfTeX-1.40.24`)
- CreationDate: `Fri Dec 18 13:53:13 2026 UTC`
- Pages: `11` (US Letter, `612 x 792 pts`)
- Byte size: `420363`
- SHA-256: `b89487e0acb6e97b789dff70bb6e0889d4ffd2fdfe7a002dfd4ff1c6361f23b3`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466975
