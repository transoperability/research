# Joint Mean--MAD--Variance Bounded-Support Risk Envelopes

- **Version:** `1.0.2` (23 December 2026)
- **Previous public version DOI:** `doi:10.5281/zenodo.25322475`
- **Concept DOI:** `10.5281/zenodo.24961794`
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled manuscript.
- `verification/verify_release.py` — Pure-rational (`fractions.Fraction`) verifier (`divs=0`, `floats=0`, `asserts=0`, `evals=0`) with dual-mode invariance and 3 negative controls.
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Verification run commands, output digest, page count, and TeX engine record.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — Release integrity checksums.

## Verification
```bash
python3 -I -S -B -W error verification/verify_release.py
python3 -I -S -B -O -W error verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552658

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649018
