# Low-Frequency Thickness Inequality and Cutoff Propagator Identities for Piecewise Constant-Gradient Alfvén Wave Layers

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (December 2026)
- **Manuscript PDF:** `Jung_2026_alfven-layer-transmission-identities.pdf` (6 pages, 357,512 bytes, `SHA-256: e2887dfded7d37b4469b7383c815438223bdd1f6073dda893f66359cb2a1570d`)

## Contents

- `Jung_2026_alfven-layer-transmission-identities.pdf` — compiled 6-page manuscript (`pdflatex`).
- `main.tex` — LaTeX source.
- `fig_alfven_transmission.pdf` and `raw/make_fig_alfven.py` — two-panel publication figure and its generator.
- `verify_alfven_sl2_gates.py` — pure standard-library exact `fractions.Fraction` verifier (16 checks, zero floats, mutation/negative/invalid-CLI controls).
- `check_independent_alfven.py` — independent checker (Part A exact rationals A1–A6; Part B complex floating-point rebuild of Eqs. 19, 21, 23, 25–28 of Lee, Chae, and Kang `arXiv:2612.37688v1`, B1–B5).
- `AlfvenSL2.lean` — core-only Lean 4 integer algebraic identity checks (no Mathlib, no `sorry`).
- `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS.txt` — metadata, exact build/verification record, and checksums.

## Reproduction

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_alfven_sl2_gates.py
python3 -O -I -S -B -W error verify_alfven_sl2_gates.py
python3 -I -S -B -W error check_independent_alfven.py
python3 -O -I -S -B -W error check_independent_alfven.py
```

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622579
