# SELF-W2-P01-OQ53 (1.0.1)

**Title:** All-m Algebraic Classification of Clipped L-Shaped Apery Sets, Split Eviction Drops, and Complete Modulo-4 Closure
**Author:** Henry Chan Jung (B2AGI, TRANSOPERABILITY)
**ORCID:** 0009-0007-6512-3326
**Status:** Pre-release research package

## Contents
- `paper/main.pdf` — 4-page US Letter manuscript (compiled with pdflatex, zero warnings/errors/overfulls/underfulls)
- `paper/main.tex` — LaTeX source with embedded TikZ figure
- `verification/verify_self_w2_p01_oq53.py` — Strict pure-integer dual-mode verifier (stdlib `sys` only, zero floats, zero divisions, zero modulo, zero asserts)
- `SHA256SUMS` — SHA-256 digests of all packaged files

## Reproducing Verification
```bash
python3 -I -B verification/verify_self_w2_p01_oq53.py
python3 -I -B -O verification/verify_self_w2_p01_oq53.py
python3 -I -B verification/verify_self_w2_p01_oq53.py --negative
```
Expected result: `8/8 PASS` with exit code `0` in both normal and `-O` modes (`DUAL_MODE_DIFF=0`), and exit code `1` under `--negative`.

## Building the PDF
```bash
cd paper && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex
```

Version: 1.0.1 (DOI: https://doi.org/10.5281/zenodo.25432486)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510105
