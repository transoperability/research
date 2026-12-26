# Asynchronous Timing Invariance and Codimension-One Topological Collision Barriers in the Magic Photo Cube

This archive contains the manuscript and pure-Python exact rational verifier for **Asynchronous Timing Invariance and Codimension-One Topological Collision Barriers in the Magic Photo Cube** (Version 1.0.0).

## Contents
- `paper/main.tex`: LaTeX source of the research note.
- `paper/main.pdf`: Compiled 3-page US Letter PDF.
- `evidence/verify.py`: Pure standard-library exact integer and `Fraction` verifier.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.md`: Clean-room verification record.
- `SHA256SUMS`: SHA-256 checksums for all tracked files.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621110
