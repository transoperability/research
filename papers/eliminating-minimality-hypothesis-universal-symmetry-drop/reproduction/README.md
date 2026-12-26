# Eliminating the Minimality Hypothesis in the Universal Symmetry-Drop Ceiling for Numerical Semigroups (Version 1.0.4)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** 1.0.4 (December 2026)  
**Previous version:** `doi:10.5281/zenodo.25554357` (v1.0.3; concept: `doi:10.5281/zenodo.25474179`)  
**License:** CC-BY-4.0

## Overview

This archive contains the Version 1.0.4 manuscript, LaTeX source, vector figure, figure generator, and standalone pure-integer / `fractions.Fraction` Python verifier for the unconditional universal symmetry-drop ceiling `t(S) - e(S) <= T*(d_m(S))`, the exact low-drop non-minimal penalty dichotomy (`0 <= d <= 4`), and the `k`-fold Apéry convolution theorem.

## Release Contents

- `nonmingen_1.0.4.pdf` — Compiled 12-page A4 manuscript (`470993` bytes, SHA-256 `36328cf0d4b868350689bb3d5e2473ac0f1d7ff0ab23929f2dc1e6c2d642bf63`).
- `main.tex` — Complete LaTeX source (`pdflatex`, 3 passes, 0 warnings, SHA-256 `62ae5086fe6d1be5615c674ef83b3f33e2dcd633de900c828fa887a2472c0c8d`).
- `fig_nonmingen.pdf` — Two-panel vector figure (byte-identical to Version 1.0.3, SHA-256 `c16900cca9ee09126d71406e2bf5ad1a470934a69f5bc8b61b7f7dc4e5fe6a62`).
- `make_fig_nonmingen.py` — Figure generation script (byte-identical to Version 1.0.3, SHA-256 `fa70f1449af1a1ad7337159cefa259f0b82cb160b1a75d677c19b270f8305d77`).
- `verify_nonmingen.py` — Standalone exact verifier (SHA-256 `74f99db9632047c537830f005ec236561732c09624a153686a0ee05deed7a033`).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Summary of Version 1.0.4 post-release review proof and verifier updates.
- `RUN_RECORD.txt` — Exact PDF build and dual-mode verification record.
- `SHA256SUMS.txt` — SHA-256 integrity manifest for all files in the archive.

## Reproducing the Verification

```bash
python3 -I -S -B -W error verify_nonmingen.py
python3 -O -I -S -B -W error verify_nonmingen.py
python3 -I -S -B -W error verify_nonmingen.py --negative
```

Both standard and `-O` runs exit with status `0`, produce empty `stderr`, and emit byte-identical `stdout` (SHA-256 `14d524b9d93728284f89c083464407ce2a68a9e538766c4ab4af6984d3e3989b`). Running with `--negative` triggers four failure-injection traps and exits with status `2`.

## Integrity Check

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648299
