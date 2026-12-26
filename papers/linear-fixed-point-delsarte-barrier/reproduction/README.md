# An Explicit Rate-1/2 Real-Code Barrier to Multi-Degree Delsarte–Farkas Bounds and Componentwise Dual Weight-3 Packing for Linear Boolean Fixed-Point Codes

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/`, `https://www.transoperability.org/`), ORCID `0009-0007-6512-3326`

Version: 1.0.2 (post-release review revision of Version 1.0.1, `doi:10.5281/zenodo.25548693`; Concept DOI `doi:10.5281/zenodo.25314321`)

## Contents

- `paper/Jung_2026_linear-fixed-point-delsarte-barrier-1.0.2.pdf` — compiled manuscript (Version 1.0.2, 9 pp. A4).
- `paper/main.tex` — LaTeX source.
- `verification/verify_delsarte_barrier.py` — standalone standard-library exact-integer verifier (zero floats, zero true-division operators, zero `assert` statements, read-only, with an optional `--negative` control mode; byte-identical across isolated normal and `-O` modes).
- `CITATION.cff` — citation metadata.
- `CHANGELOG.md` — summary of changes from Version 1.0.1 and Version 1.0.0.
- `RUN_RECORD.md` — clean-room verification log and exact PDF build record.
- `SHA256SUMS` — SHA-256 manifest of all bundled files (excluding itself).

## Replay

Run from this extracted directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_delsarte_barrier.py
python3 -O -I -S -B -W error verification/verify_delsarte_barrier.py
python3 -I -S -B -W error verification/verify_delsarte_barrier.py --negative  # exits with code 2
```

Concept record (all versions): https://doi.org/10.5281/zenodo.25314321
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25548693

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616810
