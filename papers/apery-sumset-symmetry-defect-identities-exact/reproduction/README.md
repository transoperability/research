# Apéry-Sumset Symmetry-Defect Identities, Exact Characterization of Symmetric and Pseudo-Symmetric Numerical Semigroups, and the Realizable One-Step Hole-Burst Ceiling on Positive Syzygy Boxes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.2` (December 2026)
- **Concept DOI:** `10.5281/zenodo.25454904`
- **Previous version:** `10.5281/zenodo.25515765` (Version 1.0.1)
- **License:** CC-BY-4.0

## Package Contents

- `Jung_2026_apery-sumset-symmetry-defect-identities-exact.pdf` — Compiled manuscript (8 pages, 460011 bytes, SHA-256 `5d91d96532d069869a020d97b787f1a263e89d2059c8b09f175d587aba1c0ccc`)
- `main.tex` — LaTeX manuscript source (33412 bytes, SHA-256 `0c1e6a1c8cef6dbe484c2938040823c55c16bc1ad95b64945efbd031ad4db10c`)
- `fig_symholeburst.pdf` — Vector figure (39169 bytes, SHA-256 `5af9e2b1b7d46ad1b7dea332021009b5845f63a8488ec389af66933c222f6ffd`)
- `verify_symholeburst.py` — Standalone pure-Python exact integer/rational verifier (17475 bytes, SHA-256 `7a21aca6d48e43dc8b34968e6ca6f6b893b7fdf6a2c8163cb04d991b3ee95d67`)
- `CITATION.cff` — Machine-readable citation metadata
- `CHANGELOG.md` — Summary of changes from Version 1.0.1
- `RUN_RECORD.txt` — Exact build and verification record
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files

## Reproducing the Exact Verification

`verify_symholeburst.py` uses only the Python standard library (`fractions`, `sys`), zero floating-point operations, and zero `assert` statements.

```bash
python3 -I -S -B -W error verify_symholeburst.py
python3 -I -S -B -O -W error verify_symholeburst.py
python3 -I -S -B -W error verify_symholeburst.py --negative
```

- Both standard and `-O` runs exit with status `0`, emit empty `stderr`, and produce byte-identical `stdout` (SHA-256 `9ba4a7da12ead6206db57c7b4bf18129196bf7335f69445600c7df5e8c38f5b7`).
- The `--negative` control tests the false single-coordinate pseudo-symmetry claim on `a = (5, 6, 7)` and exits with status `2`.
- Any unrecognized CLI flag exits with status `2`.

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25635433
