# Verification & Build Run Record — Version 1.0.4

- **Paper:** Reflection-Aligned Non-Multiplicity Apéry Hybrids: Positive Excess at d = 6, Super-Linear Excess at d = 8, Exact floor((d^2 - 6d + 6)/3) Attainment, and Runner-Up Gap Rigidity
- **Version:** 1.0.4 (post-release review revision of v1.0.3, `doi:10.5281/zenodo.25554311`)
- **Concept DOI (all versions):** `10.5281/zenodo.25472737`
- **Date:** 2026-12-24
- **Python:** `Python 3.11.2`
- **LaTeX:** `pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)`

## 1. Standalone Exact Verifier (`verify_refalignnm.py`)

Unchanged from v1.0.3 (`15851` bytes, SHA-256 `18c55be99760884e0918b01e027c12b0034b6688b02e00d25b2f516006798157`).

- `python3 -I -S -B -W error verify_refalignnm.py` -> **PASS** (`VERIFICATION COMPLETE: defects=0`, exit code `0`)
- `python3 -O -I -S -B -W error verify_refalignnm.py` -> **PASS** (byte-identical stdout to non-`-O` run, exit code `0`)
- `python3 -I -S -B -W error verify_refalignnm.py --full` -> **PASS** (`VERIFICATION COMPLETE: defects=0`, covers Table 1 rows `d = 12..14` and sharpness sweep `d = 7..120`, exit code `0`)
- `python3 -I -S -B -W error verify_refalignnm.py --negative` -> **PASS** (`NEGATIVE SUMMARY: 4/4 traps triggered`, exit code `2`)

## 2. Figure & PDF Build

- `python3 make_fig.py` -> regenerated `fig_refalignnm.pdf` (`38640` bytes, SHA-256 `a4ed882828efb86e73a56738ead36a7057e13195f3120f0a06a33e09d0541003`) with updated Panel (b) heading.
- 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` -> `refalignnm_1.0.4.pdf` (`8` pages, A4, `0` warnings, `0` overfull/underfull hboxes, `430779` bytes, SHA-256 `fa368464046468d2e50686172b5fb615a36fd0fce29231b065c7ca597fbe5146`).
- Visual inspection completed across rendered PNGs of key pages (Page 1, Page 5, Page 6, Page 7, Page 8).

## 3. Core File Checksums (see `SHA256SUMS.txt` for full manifest)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `refalignnm_1.0.4.pdf` | 430779 | `fa368464046468d2e50686172b5fb615a36fd0fce29231b065c7ca597fbe5146` |
| `main.tex` | 32781 | `8a5529a18c97b3e7afc45451fe88be063b4fbe7b960bcff4ad9d107ed036fa58` |
| `fig_refalignnm.pdf` | 38640 | `a4ed882828efb86e73a56738ead36a7057e13195f3120f0a06a33e09d0541003` |
| `make_fig.py` | 4947 | `190683a1f79152264e96cb2fac04981c71afcde560913846a4ab93e7674510db` |
| `verify_refalignnm.py` | 15851 | `18c55be99760884e0918b01e027c12b0034b6688b02e00d25b2f516006798157` |

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25648276
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
