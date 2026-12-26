# Exact Pure-Ray Envelope-Jump Attainment, Parity Dichotomy, and Three-Generator Clipping Rigidity

**Version:** 1.0.5 (December 25, 2026)  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF (US Letter).
- `verification/verify_pure_ray_envelope.py` — Pure-integer dual-mode verification script (standard library `sys` only; zero floats, zero division operators, zero `assert` statements).
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 checksums for package contents.

## Verification
```bash
python3 -I -S -B -W error verification/verify_pure_ray_envelope.py
python3 -I -S -B -O -W error verification/verify_pure_ray_envelope.py
python3 -I -S -B -W error verification/verify_pure_ray_envelope.py --negative
python3 -I -S -B -W error verification/verify_pure_ray_envelope.py --bogus
```

Expected output: `SUMMARY passed=9 failed=0` (exit 0) in both standard and `-O` modes with identical output; `SUMMARY passed=8 failed=1` (exit 1) in `--negative` mode; usage error (exit 2) for unknown flags.

Previous public version (1.0.4): https://doi.org/10.5281/zenodo.25616264  
Concept DOI: https://doi.org/10.5281/zenodo.25429987


Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616264

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628557
