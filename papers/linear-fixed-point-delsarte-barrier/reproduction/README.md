# An Explicit Rate-1/2 Real-Code Barrier to Multi-Degree Delsarte–Farkas Bounds and Componentwise Dual Weight-3 Packing for Linear Boolean Fixed-Point Codes

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/`, `https://www.transoperability.org/`), ORCID `0009-0007-6512-3326`

Version: 1.0.3 (post-release review revision of Version 1.0.2, `doi:10.5281/zenodo.25616810`; Concept DOI `doi:10.5281/zenodo.25314321`)

## Contents

- `paper/Jung_2026_linear-fixed-point-delsarte-barrier_1.0.3.pdf` — compiled manuscript (Version 1.0.3, A4).
- `paper/main.tex` — LaTeX source.
- `verification/verify_delsarte_barrier.py` — standalone standard-library exact-integer verifier (zero floats, zero true-division operators, zero `assert` statements, read-only, with `--negative` and `--mutate 1|2` control modes; byte-identical across isolated normal and `-O` modes).
- `CITATION.cff` — citation metadata.
- `CHANGELOG.md` — summary of changes from Versions 1.0.2, 1.0.1, and 1.0.0.
- `RUN_RECORD.md` — clean-room verification log and exact PDF build record.
- `SHA256SUMS.txt` — SHA-256 manifest of all bundled files (excluding itself).

## Replay

Run from this extracted directory:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_delsarte_barrier.py
python3 -O -I -S -B -W error verification/verify_delsarte_barrier.py
python3 -I -S -B -W error verification/verify_delsarte_barrier.py --negative   # exits with code 2
python3 -I -S -B -W error verification/verify_delsarte_barrier.py --mutate 1   # exits with code 1
python3 -I -S -B -W error verification/verify_delsarte_barrier.py --mutate 2   # exits with code 1
```

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept record (all versions): https://doi.org/10.5281/zenodo.25314321  
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25616810

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650313
