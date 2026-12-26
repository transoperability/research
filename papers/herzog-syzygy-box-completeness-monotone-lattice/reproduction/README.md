# Herzog Syzygy-Box Completeness, Monotone Lattice Walks, and Full Palindromic Set Equality for Non-Symmetric 3-Generator Numerical Semigroups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0 | **DOI:** `10.5281/zenodo.25450159` | **License:** CC-BY-4.0

## Contents
- `herzogbox_frob_boundary_1.0.0.pdf` — Compiled 6-page manuscript PDF.
- `main.tex` — Complete LaTeX source.
- `fig_herzogbox_frob.pdf` — Two-panel publication figure (Monotone Herzog Syzygy Walk and three-face sharpness).
- `verify_herzogbox_frob.py` — Standalone pure-Python exact integer/rational verification suite (stdlib `fractions` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — Cryptographic checksums for archive integrity.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B verify_herzogbox_frob.py
python3 -I -S -B -O verify_herzogbox_frob.py
python3 -I -S -B verify_herzogbox_frob.py --negative   # expected exit code 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25450159
