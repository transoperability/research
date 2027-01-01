# Ultra-Stiff Coupling Collapses Both Twisted Seam Families in C12 Large-Grid 3D Morse Perfection

Version 1.0.4 (January 1, 2027). Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com`).

License: CC-BY-4.0. Concept DOI: `10.5281/zenodo.25509302` · Previous versions: v1.0.3 (`10.5281/zenodo.25772360`), v1.0.2 (`10.5281/zenodo.25728969`), v1.0.1 (`10.5281/zenodo.25721726`), v1.0.0 (`10.5281/zenodo.25509303`) · Predecessor concept DOI: `10.5281/zenodo.25507205`.

Keywords: 3D mapping torus, C12 fiber, ultra-stiff coupling, phase diagram, half-twist, point inversion, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT.

## Contents

- `c12-ultra-stiff-collapse-1.0.4.pdf` — compiled manuscript (3 pages, A4, `pdfTeX`, T1/Latin Modern, 120,593 bytes, SHA-256 `cbdd44fa8c163bffc9bfd4a306eae11719ce2ba955194eb93e5534a24b7b8217`).
- `c12-ultra-stiff-collapse-1.0.4.tex` — LaTeX source (18,629 bytes, SHA-256 `f18802203b5803f9dd58c63eaa99b361f563f71dd735ab4786d4ab4809d2497f`).
- `evidence/verify.py` — pure-stdlib exact integer verifier (16,884 bytes, SHA-256 `a36858791e9942848ba5a0e452b4cbe56186106bd82406a13f99504b63230afb`; zero floats, zero `/` or `//`, zero `assert`, `pathlib`-only; Davis-Kahan constant `4`; fail-fast `--negative` exits `1` rejecting the broken `norm2^3` exponent; unknown flags exit `2`).
- `evidence/exploratory_sweep.py` — exploratory `float64` all-mode sweep script (2,630 bytes, SHA-256 `244d7929ee91751dae13151a5b3eb58162f920f080e33e26a448447caff463f6`; accepts optional `wz` arguments up to `10^9` and flushes per line).
- `witnesses/c12_ultra_stiff_1e6_witnesses.json` — 20 certified witnesses at integer eigenvector scale `10^30` (182,678 bytes, SHA-256 `bdb1149c4073ad98e4485e818522361a425b1a99b3dd7e5c6485c0a0fd3867ed`).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Running the checks

```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
python3 -I -B evidence/verify.py --negative
```

Concept record: https://doi.org/10.5281/zenodo.25509302

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25869837
