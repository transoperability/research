# Canonical Trace Bitmask, Zero-Trace Locus, and Conjectural Asymptotic Density for <x, x-d, x-1, x+1>

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
**Version:** 1.0.4 (December 25, 2026)

## Contents
- `paper/main.tex` — Complete LaTeX manuscript (US Letter).
- `paper/main.pdf` — Compiled PDF document.
- `verification/verify_self_w2_p01_oq63.py` — Pure-integer standard-library verification script (`sys` only; zero floating-point arithmetic, zero division/modulo operators, zero `assert` statements), including strict CLI argument validation and an independent definition-level `tr(S) = K + (S - K)` check.
- `CHANGELOG.md` — Revision summary through Version 1.0.4.
- `SHA256SUMS` — SHA-256 manifest for all files in the package.

## Reproduction
```bash
python3 -I -S -B -W error verification/verify_self_w2_p01_oq63.py
python3 -I -S -B -O -W error verification/verify_self_w2_p01_oq63.py
python3 -I -S -B verification/verify_self_w2_p01_oq63.py --negative
python3 -I -S -B verification/verify_self_w2_p01_oq63.py --bogus   # exits 2
```

- Concept DOI: https://doi.org/10.5281/zenodo.25467756
- Previous version (1.0.2): https://doi.org/10.5281/zenodo.25553540
- Previous version (1.0.3): https://doi.org/10.5281/zenodo.25603887
- Current archive (1.0.4): version DOI pending assignment

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616696
