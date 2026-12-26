# Offset Independence, Parity Period-Halving, and Breakdown of Triangular Colength on the Bounded Branches of <x-d, x-w, ..., x+w> (Version 1.0.5)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
**Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
**Date:** December 25, 2026

This package contains the manuscript, LaTeX source, and exact pure-integer verification script for the numerical semigroup family

  S_{w,a}(p, d) = <x - d, x - w, ..., x + w>,   x = p*d + a.

## Contents

- `paper/main.pdf` — Typeset US Letter manuscript (4 pp.).
- `paper/main.tex` — Self-contained LaTeX source (including TikZ figure).
- `verification/verify_offset_independence.py` — Exact pure-integer Python standard-library verifier (`sys` only; zero floating-point arithmetic, zero division operators, zero `assert` statements; Gates 1–11).
- `CHANGELOG.md` — Version history and delta summary.
- `SHA256SUMS` — SHA-256 digests of the package files.

## Reproducing the Verification

Expected runtime: roughly 35–90 seconds per run depending on CPU load.

Run the verifier in both standard and optimized modes, and confirm byte-identical output with exit code `0` (`SUMMARY: 11/11 PASS`):

    python3 -I -S -B -W error verification/verify_offset_independence.py
    python3 -I -S -B -O -W error verification/verify_offset_independence.py

Run the negative control and confirm exit code `1` with `SUMMARY: 0/11 PASS`:

    python3 -I -S -B -W error verification/verify_offset_independence.py --negative

Unrecognized CLI arguments are rejected with exit code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25467862

Previous public version (1.0.4): https://doi.org/10.5281/zenodo.25616338

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620335
