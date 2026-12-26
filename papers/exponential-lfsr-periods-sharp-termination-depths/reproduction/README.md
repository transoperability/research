# Exponential LFSR Periods, Sharp Termination Depths, and the Exact Dynamical Spectrum of Iterated Asymmetric-Kernel Non-Contingency

- **Version:** `1.0.0`
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **Date:** 2026-12-15

## Contents
- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled PDF (byte-identical to standalone release PDF).
- `verification/verify_iterated_dynamics.py` — Zero-dependency pure-integer Python 3 verifier with built-in AST self-audit.
- `CITATION.cff`, `LICENSE`, `SHA256SUMS` — Citation metadata, MIT license, and root SHA-256 manifest.

## Reproducing Verification
```bash
python3 -I -B verification/verify_iterated_dynamics.py
python3 -I -B -O verification/verify_iterated_dynamics.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638286
