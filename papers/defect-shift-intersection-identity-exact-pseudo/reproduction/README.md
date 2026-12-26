# The Defect Shift-Intersection Identity and the Exact Pseudo-Symmetric Embedding-Dimension Trichotomy for One-Step Hole-Burst Ceilings on Positive Syzygy Boxes (Version 1.0.3)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.3` (December 2026)
- **Concept DOI:** `10.5281/zenodo.25456675`
- **Version DOI:** `10.5281/zenodo.25585440` (pending release assignment)
- **Previous versions:** `doi:10.5281/zenodo.25547746` (v1.0.2), `doi:10.5281/zenodo.25516835` (v1.0.1), `doi:10.5281/zenodo.25456676` (v1.0.0)
- **License:** CC-BY-4.0

## Overview

This archive contains the Version 1.0.3 manuscript, LaTeX source, vector figure, and standalone exact-rational Python verifier for the universal defect shift-intersection identity and the exact pseudo-symmetric embedding-dimension trichotomy `Delta_min^irr(e, 2) = min(3, e - 2)` on positive syzygy boxes.

## Release Contents

- `psymembdrop_1.0.3.pdf` — Compiled 14-page manuscript (`425833` bytes, SHA-256 `b4681ee0326bec62a75ea7fe13ae6dab7b34a8068e1ebbc8b2395f79d2da8597`).
- `main.tex` — Complete LaTeX source (`pdflatex`, 3 passes, 0 warnings, `54067` bytes, SHA-256 `4bda89d8ae35a381539a36e00d2ac8222f7099e5ab9ed75bd6cfabc7519861aa`).
- `fig_psymembdrop.pdf` — Two-panel vector figure (byte-identical to Version 1.0.1/1.0.2, `59785` bytes, SHA-256 `ae0260215cc7f9543be099e29d3d7da2b55312a2dc77aa9301eadf4c70f4649a`).
- `verify_psymembdrop.py` — Standalone exact-rational verifier (byte-identical to Version 1.0.1/1.0.2, `16362` bytes, SHA-256 `c5fea2c7764075658a19d0d915e846c8cc2d6c319caac972dcd45e7111aaff62`; `fractions.Fraction` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Summary of Version 1.0.3 post-release review corrections.
- `RUN_RECORD.md` — Exact PDF build and dual-mode verification record.
- `SHA256SUMS.txt` — SHA-256 integrity manifest covering all packaged files (excluding itself).

## Reproducing the Verification

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_psymembdrop.py
python3 -O -I -S -B -W error verify_psymembdrop.py
python3 -I -S -B -W error verify_psymembdrop.py --negative
```

Both standard and `-O` runs exit with status `0`, produce empty `stderr`, and emit byte-identical `stdout` (SHA-256 `fa257a90a0a4c55502c334aeb654aa8d87f80f50deac725181e09a002aad4a16`). The `--negative` control tests the refuted linear bound `Delta_{a_k}(a) >= e - 2` and exits with status `2` upon hitting `P_6 = <7, 8, 9, 10, 11, 13>` (`Delta_7(P_6) = 3 < 4`).

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25585440
