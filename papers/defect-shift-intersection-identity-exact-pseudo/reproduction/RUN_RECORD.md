# Deterministic Build and Verification Record — Version 1.0.3

- **Title**: The Defect Shift-Intersection Identity and the Exact Pseudo-Symmetric Embedding-Dimension Trichotomy for One-Step Hole-Burst Ceilings on Positive Syzygy Boxes
- **Version**: 1.0.3 (December 2026)
- **Concept DOI**: `10.5281/zenodo.25456675` | **Version DOI**: `10.5281/zenodo.25585440` (pending release assignment)
- **Previous version**: `doi:10.5281/zenodo.25547746` (v1.0.2)
- **Update trigger**: post-release review
- **Date (UTC)**: 2026-12-24
- **Python**: 3.11.2 (exact integer / `fractions.Fraction` only; zero float literals, zero `float()`, zero `assert`, stdlib-only imports `fractions`, `sys`)

## 1. PDF Build Record
- **File**: `psymembdrop_1.0.3.pdf`
- **Compiler**: `pdflatex -interaction=nonstopmode -halt-on-error` (3 passes, 0 errors, 0 warnings, 0 overfull/underfull hboxes)
- **Pages**: 14 (Letter, `612 x 792 pts`)
- **Bytes**: `425833`
- **SHA-256**: `b4681ee0326bec62a75ea7fe13ae6dab7b34a8068e1ebbc8b2395f79d2da8597`
- **`main.tex`**: `54067` bytes, SHA-256 `4bda89d8ae35a381539a36e00d2ac8222f7099e5ab9ed75bd6cfabc7519861aa`
- **Visual Inspection**: Rendered all 14 pages to 140 DPI PNGs and inspected Title/Abstract (p. 1), Theorem 4.1(c) & proof (p. 11), Section 5 & Changes (p. 12), and Bibliography (p. 14) — zero overlaps or clipping.

## 2. Unchanged Assets (byte-identical to Version 1.0.1 / 1.0.2)
- `fig_psymembdrop.pdf`: `59785` bytes, SHA-256 `ae0260215cc7f9543be099e29d3d7da2b55312a2dc77aa9301eadf4c70f4649a`
- `verify_psymembdrop.py`: `16362` bytes, SHA-256 `c5fea2c7764075658a19d0d915e846c8cc2d6c319caac972dcd45e7111aaff62`

## 3. Exact Rational Verification (`verify_psymembdrop.py`)
- **Standard mode**: `python3 -I -S -B -W error verify_psymembdrop.py` -> exit `0`, stderr empty
- **Optimized mode**: `python3 -O -I -S -B -W error verify_psymembdrop.py` -> exit `0`, stderr empty
- **Dual-mode stdout byte-identical**: YES (SHA-256 `fa257a90a0a4c55502c334aeb654aa8d87f80f50deac725181e09a002aad4a16`, ends in `ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).`)
- **Negative control**: `python3 -I -S -B -W error verify_psymembdrop.py --negative` -> exit `2`, stderr empty (`NEGATIVE CONTROL CAUGHT: pseudo-symmetric P_6=(7,8,9,10,11,13) (e=6, gF=12) attains Delta_7=3 < e-2=4 at delta=14 (mu_7=4).`)

## 4. Packaging & Integrity
- Manifest filename unified strictly to `SHA256SUMS.txt` (covering all 7 packaged files, excluding itself).
- Deterministic archive `defect-shift-intersection-identity-exact-pseudo-reproduction-1.0.3.zip` verified via `zipfile.testzip() is None`, clean-room extraction, `sha256sum -c SHA256SUMS.txt` (7/7 OK), and dual-mode replay.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25585440
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
