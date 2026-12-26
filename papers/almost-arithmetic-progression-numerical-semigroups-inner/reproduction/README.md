# Almost-Arithmetic-Progression Numerical Semigroups, Inner-Shifted Weighted-Sum Zonotopes, and h-Scaled Box-Cap Frobenius Windows

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0 | **DOI:** `10.5281/zenodo.25449730` | **License:** CC-BY-4.0

## Contents

- `aapbox_frob_boundary_1.0.0.pdf` — Compiled manuscript (PDF).
- `main.tex` — LaTeX source of the manuscript.
- `fig_aapbox_frob.pdf` — Two-panel vector figure (outer/inner-shifted weighted-sum zonotopes and concave inner chord-length profile).
- `verify_aapbox_frob.py` — Standalone pure-Python exact integer/rational verifier (`fractions` and `sys` only; zero floating-point operations, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all packaged files.

## Verification

Run the standalone verifier in isolated normal and optimized modes, plus the intentional corruption check (expected exit code `2`):

```bash
python3 -I -S -B verify_aapbox_frob.py
python3 -I -S -B -O verify_aapbox_frob.py
python3 -I -S -B verify_aapbox_frob.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25449730
