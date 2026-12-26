# Bounded-support Value-at-Risk moment envelopes and coincidence with conditional value-at-risk

Manuscript `SELF-24961794-H3` (`1.0.0`), companion to Concept DOI `10.5281/zenodo.24961794` (public release `1.0.0`: `doi:10.5281/zenodo.24961795`).

## Contents
- `paper/main.pdf` — Compiled manuscript (A4, 5 pages).
- `paper/main.tex` — LaTeX source.
- `verification/verify_release.py` — Standard-library pure-integer rational verifier.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25396477
