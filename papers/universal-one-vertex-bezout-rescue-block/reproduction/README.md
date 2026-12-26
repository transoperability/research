# Universal One-Vertex Bézout Rescue and Block-Size Asymmetry on the Lorentzian Boundary of Diagonally Scaled Cut Cones (Version 1.0.4)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** 1.0.4 (December 2026)  
**Previous version:** `doi:10.5281/zenodo.25554618` (v1.0.3; concept: `doi:10.5281/zenodo.25404645`)  
**License:** CC-BY-4.0

## Release Contents

- `one-vertex-bezout-rescue_1.0.4.pdf` — Compiled 9-page A4 manuscript (`399695` bytes, SHA-256 `3d0cecd6b6c66d4342118a81dab6cf538c78e2eadc21191061edd3eeae8faa67`).
- `one-vertex-bezout-rescue.tex` — Complete LaTeX source (`pdflatex`, 3 passes, 0 warnings, SHA-256 `384747b13edad0d59450d8c55769ddfcdbb22e5fe3a2f35917889d3d903cea2e`).
- `verify_one_vertex_rescue.py` — Standalone pure-rational Python verifier (byte-identical to Version 1.0.3, SHA-256 `d3d89e75c137838e8f94f640d7ab3ef4f51b15f42f040d1d9cd8be03ad439c8d`).
- `CITATION.cff`, `CHANGELOG.md`, `LICENSE`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Reproducing the Verification

```bash
python3 -I -B verify_one_vertex_rescue.py
python3 -O -I -B verify_one_vertex_rescue.py
python3 -I -B verify_one_vertex_rescue.py --negative
```

Both standard and `-O` runs exit with status `0`, produce empty `stderr`, and emit byte-identical `stdout` (SHA-256 `64c0f1c2e52a342bf6ac0aed0dc0baa86a13dbc7a2a2013111bf6a0936a6bfe0`). Running with `--negative` exits with status `2`.

## Integrity Check

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648762
