# Nesting bounds and exact tree counts for general N-point-mass gravitational lens critical curves

Private research draft `SELF-24729917-H1` (`1.0.0`, `EXTERNAL_RELEASE: HOLD`), companion to Concept DOI `10.5281/zenodo.24729917` (public release `1.0.1`: `doi:10.5281/zenodo.24981013`).

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled 3-page A4 PDF.
- `verification/verify_release.py` — Standard-library pure-integer verifier (AST compliant).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Clean-Room Replay

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
```

Expected output:

```text
RELEASE_REPLAY_PASS census=5 bounds=15 pos_ctrl=3 neg_ctrl=3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25290366
