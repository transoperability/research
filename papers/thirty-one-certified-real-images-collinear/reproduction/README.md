# Thirty-One Certified Real Images and the Collinear Ordering Atlas for the Two-Plane (2,2) Gravitational Lens

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Web: https://www.transoperability.com · https://www.transoperability.org
Date: 17 December 2026
Previous versions:
- v1.0.1: https://doi.org/10.5281/zenodo.25328877
- v1.0.0: https://doi.org/10.5281/zenodo.25324613

## Contents

- `main.pdf` — Compiled A4 manuscript (12 pages).
- `main.tex` — Complete LaTeX source.
- `verification/verify_two_plane_31_images.py` — Pure Python 3.9+ standard-library exact-rational verifier (zero floating-point operations, zero `/` operators, zero `assert` statements, zero file writes).
- `RUN_RECORD.md` — Deterministic dual-mode replay log and revision summary.
- `SHA256SUMS` — Cryptographic checksums for all package files.

## Verification Replay

Run both commands from the package root and confirm byte-identical output:

```bash
python3 -I -B verification/verify_two_plane_31_images.py > run_normal.txt
python3 -I -B -O verification/verify_two_plane_31_images.py > run_opt.txt
diff -u run_normal.txt run_opt.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25340120
