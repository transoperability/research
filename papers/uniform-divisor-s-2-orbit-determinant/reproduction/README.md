# Uniform-Divisor (s+2)-Orbit Determinant Certificates for Non-Coprime Sums and the Complete Unconditional Two-Block Diagonal Strict-Floor Theorem on the Lorentz Cut-Cone Boundary

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version**: 1.0.0
- **DOI**: `10.5281/zenodo.25467321`
- **License**: CC-BY-4.0

## Contents

- `main.pdf` — Compiled manuscript (5 pages, A4, zero LaTeX warnings/overfulls).
- `main.tex` — Complete LaTeX source with 25 references.
- `fig_noncoprimefloor.pdf` — Two-panel vector figure summarizing unrestricted two-block diagonal verification (`n = 2,065`) and non-coprime multi-negative-block certificates (`n = 3,798`).
- `verify_noncoprimefloor.py` — Pure-stdlib exact rational verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Reproducible dual-mode execution transcript and negative control output.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproducible Verification

```bash
python3 -I -S -B verify_noncoprimefloor.py
python3 -I -S -B -O verify_noncoprimefloor.py
python3 -I -S -B verify_noncoprimefloor.py --negative   # exits with status 2
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467321
