# Complete Classification of H*(p1, p2; p1, p1) for All 2 <= p1 < p2, Universal Modular-Collision Jumps, and the Sharp p1 in {2, 3} Threshold Above 1/2 on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0  
**License:** CC-BY-4.0  
**DOI (placeholder):** `10.5281/zenodo.25466991`

## Contents
- `main.pdf` — Compiled 7-page manuscript (A4, 0 warnings, 0 overfull boxes).
- `main.tex` — Complete LaTeX source with 34 references.
- `fig_generalp1jump.pdf` — Two-panel vector figure (sharp p1 in {2, 3} threshold above 1/2 and g >= 2 jump annihilation at p1 = 6).
- `verify_generalp1jump.py` — Standalone pure-stdlib exact rational verifier (`fractions.Fraction`, `sys` only; zero floats; zero `assert`s; 891 checks).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification command outputs, dual-mode diff, and negative control output.
- `SHA256SUMS.txt` — SHA-256 digests of the 7 payload files in this bundle.

## Reproducibility
```bash
python3 -I -S -B verify_generalp1jump.py
python3 -I -S -B -O verify_generalp1jump.py
python3 -I -S -B verify_generalp1jump.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466991
