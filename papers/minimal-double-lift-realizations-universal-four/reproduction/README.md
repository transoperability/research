# Minimal Double-Lift Realizations, Universal Four-Orbit Determinant Certificates in Case B, and the Complete All-Coprime Two-Block Diagonal Strict-Floor Theorem on the Lorentz Cut-Cone Boundary

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version**: 1.0.0
- **DOI**: `10.5281/zenodo.25466853`
- **License**: CC-BY-4.0

## Contents

- `main.pdf` — Compiled manuscript (5 pages, A4, zero LaTeX warnings/overfulls).
- `main.tex` — Complete LaTeX source with 24 references.
- `fig_casebfloor.pdf` — Two-panel vector figure summarizing all-coprime exact Q-rank verification (`n = 1,373`) and Case B four-orbit determinant certificates (`n = 1,572`).
- `verify_casebfloor.py` — Pure-stdlib exact rational verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Reproducible dual-mode execution transcript and negative control output.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproducible Verification

```bash
python3 -I -S -B verify_casebfloor.py
python3 -I -S -B -O verify_casebfloor.py
python3 -I -S -B verify_casebfloor.py --negative   # exits with status 2
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466853
