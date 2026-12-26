# Refutation of the v_3 <= 15 Barrier at Precision 3^16 = 43,046,721: First v_3 >= 16 Witnesses at t = 40 and Algebraic Origin of Q_3^p (mod 9) Cancellation

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
**Web:** transoperability.com · transoperability.org  
**Version:** 1.0.0  
**Date:** December 19, 2026  
**Status:** Preprint archive

## Contents
- `paper/main.pdf` — Compiled 2-page A4 preprint manuscript.
- `paper/main.tex` — Complete LaTeX source.
- `paper/fig_mod43046721_break16.pdf` — Vector figure (Panel A: `Q_3^p mod 9` omission heatmap; Panel B: first `v_3 >= 16` witnesses at `t = 40 = (1111)_3`).
- `verification/verify_mod43046721_break16.py` — Standalone read-only exact-arithmetic verifier (Python 3.9+/3.12+ standard library only: `fractions`, `sys`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS` — Metadata, history, run record, and checksums.

## Verification
```bash
python3 verification/verify_mod43046721_break16.py
```
Expected result: `TOTAL: 20/20 PASS` (exit code `0`).
Stdout SHA-256: `159b3556b983485f26f193531a4a936b211db943911a9d16afa9500f26288aee`.

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25416528
