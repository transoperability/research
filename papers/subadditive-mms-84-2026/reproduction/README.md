# Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))  
**Version:** 1.0.0  
**Date:** December 2026  
**DOI:** `10.5281/zenodo.25579943`

## Overview

This repository contains the manuscript (`main.tex`, `main.pdf`) and exact integer verification script (`verify_subadditive_mms_84.py`) for *"Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations"*, optimizing the polynomial-time constant in Theorem 2 of Neogi, Pashkovich, and Swamy (`arXiv:2612.35816v1`) from `1/271` to `1/84` for all `n >= 1` (`1/85` via a single branch for `n >= 2`, and `1/(80 + O((log n)/n))` asymptotically).

## Contents

- `main.tex` — Complete LaTeX source of the manuscript.
- `main.pdf` — Compiled PDF manuscript.
- `verify_subadditive_mms_84.py` — Standalone Python 3.9+ exact integer verifier (standard library only, zero floating-point operations, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `LICENSE` — License terms (CC-BY-4.0 for text, MIT for code).
- `SHA256SUMS.txt` — SHA-256 integrity manifest for all release files.

## Verification

Run the exact integer verifier in both standard and optimized isolated modes and confirm byte-identical output:

```bash
python3 -I -S -B -W error verify_subadditive_mms_84.py > out_norm.txt
python3 -O -I -S -B -W error verify_subadditive_mms_84.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
cat out_norm.txt
```

Expected final lines:

```text
TOTAL_FNV1A_64=430f3e32fe9fbbb3
STATUS=PASS_ALL
```

Verify the fail-closed negative tests (each must exit with code `1`):

```bash
python3 -I -S -B -W error verify_subadditive_mms_84.py --negative 1
python3 -I -S -B -W error verify_subadditive_mms_84.py --negative 2
python3 -I -S -B -W error verify_subadditive_mms_84.py --negative 3
```

Verify file integrity:

```bash
sha256sum -c SHA256SUMS.txt
```

## Building the PDF

```bash
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25579943
