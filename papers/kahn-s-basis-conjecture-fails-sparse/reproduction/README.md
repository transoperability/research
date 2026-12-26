# Kahn's Basis Conjecture Fails for Sparse Paving Matroids ($P_8''$ and $P_8$), with a Divisibility Law for Harvey's Wheel Arrays

**Status:** Preprint (Version 1.0.0)
**Date:** December 25, 2026
**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · b2agi.com · transoperability.com · transoperability.org · ORCID 0009-0007-6512-3326

## Overview

Accompanying preprint and exact-verification package showing that Harvey's $n = 4$ array (`arXiv:2612.37886v1`) admits no Kahn selection for the sparse paving matroids $P_8''$ and $P_8$ (with $P_8''$ relaxation-minimal on the array), establishing the necessary divisibility law $m \mid rc$ for Harvey's wheel arrays $H_{2m}(r,c)$, and exhaustively certifying Kahn's conjecture for rank-$3$ arrays using two distinct bases.

## Repository Structure

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled PDF.
- `verification/check_independent_kahn.py` — Independent exact checker (`SUMMARY 30/30 PASS_ALL`).
- `verification/check_independent_kahn.out` — Recorded stdout from `check_independent_kahn.py`.
- `verification/verify_kahn_package.py` — Companion Python verifier.
- `verification/verify_kahn_package_c99.c` — Companion C99 verifier.
- `verification/KahnPackage.lean` — Lean 4 verification (`thm03_m4sp_kahn_unsolvable` proves $P_8''$ no-selection; `thm04`–`thm09` verify derived conditions or take counting as hypotheses).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 digests for all packaged files.

## Reproducing the Checks

```bash
python3 verification/check_independent_kahn.py
```

Expected final line: `SUMMARY 30/30 PASS_ALL`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618370
