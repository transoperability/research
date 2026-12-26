# Reflection-Aligned Non-Multiplicity Apéry Hybrids: Positive Excess at d = 6, Super-Linear Excess at d = 8, Exact floor((d^2 - 6d + 6)/3) Attainment, and Runner-Up Gap Rigidity

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Affiliation:** B2AGI · TRANSOPERABILITY (`transoperability.com` · `.org`)  
**Version:** 1.0.4 (2026-12-24)  
**Concept DOI (all versions):** `10.5281/zenodo.25472737`  
**Previous Version:** `10.5281/zenodo.25554311` (v1.0.3)

## Overview

This reproduction archive accompanies Version 1.0.4 of the paper. It contains the LaTeX source (`main.tex`), compiled PDF (`refalignnm_1.0.4.pdf`), figure generator (`make_fig.py`) and vector figure (`fig_refalignnm.pdf`), standalone zero-dependency exact integer/rational Python verifier (`verify_refalignnm.py`), citation metadata (`CITATION.cff`), changelog (`CHANGELOG.md`), verification record (`RUN_RECORD.md`), and SHA-256 manifest (`SHA256SUMS.txt`).

## Exact Verification

`verify_refalignnm.py` uses only the Python 3 standard library (`fractions`, `sys`) with zero floating-point arithmetic and zero `assert` statements.

```bash
# Default exact verification (byte-identical under -O)
python3 -I -S -B -W error verify_refalignnm.py
python3 -O -I -S -B -W error verify_refalignnm.py

# Extended range (covers Table 1 rows d = 12..14 and sharpness sweep d = 7..120)
python3 -I -S -B -W error verify_refalignnm.py --full

# Adversarial negative traps (4/4 traps trigger; exits with status 2)
python3 -I -S -B -W error verify_refalignnm.py --negative
```

## Checksum Verification

```bash
sha256sum -c SHA256SUMS.txt
```

## Core File Inventory

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `refalignnm_1.0.4.pdf` | 430779 | `fa368464046468d2e50686172b5fb615a36fd0fce29231b065c7ca597fbe5146` |
| `main.tex` | 32781 | `8a5529a18c97b3e7afc45451fe88be063b4fbe7b960bcff4ad9d107ed036fa58` |
| `fig_refalignnm.pdf` | 38640 | `a4ed882828efb86e73a56738ead36a7057e13195f3120f0a06a33e09d0541003` |
| `make_fig.py` | 4947 | `190683a1f79152264e96cb2fac04981c71afcde560913846a4ab93e7674510db` |
| `verify_refalignnm.py` | 15851 | `18c55be99760884e0918b01e027c12b0034b6688b02e00d25b2f516006798157` |

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648276
