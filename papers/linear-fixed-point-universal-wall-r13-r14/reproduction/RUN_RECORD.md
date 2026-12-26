# Build and Verification Record (1.0.2)

- **Version**: 1.0.2 (2026-12-22)
- **Previous version**: `10.5281/zenodo.25398094` (v1.0.1)
- **LaTeX engine**: `pdfTeX-1.40.24` (3-pass `pdflatex -interaction=nonstopmode main.tex`)
- **Output PDF**: `paper/main.pdf` — 7 pages, A4 (`595.276 x 841.89 pts`), 475950 bytes, `CreationDate: Mon Dec 21 21:14:20 2026 UTC`, SHA-256 `83d7a91f6603ca12e3ddc9f9ba0ca83898cbf67a3268dbf350cab0c328e4d341`, 0 errors, 0 warnings, 0 overfull hboxes
- **PDF `/Title`**: `The Universal Odd-Redundancy Case-2 Subspace-Rigidity Wall at n = 2^((r-1)/2), Sharp Sieve-Functional Exclusion at r = 13, and the Non-Monotone t-Threshold Window at r = 14`
- **AST audit (`verification/verify_wall_r13_r14.py`)**: `floats=0`, `asserts=0`, `divs=0` (`/` and `//`), argument-free and read-only (Python 3.9+ portable), SHA-256 `0631c7bedabbeb2b5214b375defc4eb6b7a798dc4a442043f18e8332df0ca5b5`
- **Dual-mode replay**:
  - `python3 -I -S -B verification/verify_wall_r13_r14.py` -> exit 0, stderr 0 bytes, stdout SHA-256 `9ba98c94a33e39b9f050ffcb76d22de3b82dee818b21ccafb7f90f8a9d60e558`, ends in `ALL_CHECKS_PASSED`
  - `python3 -I -S -B -O verification/verify_wall_r13_r14.py` -> exit 0, stderr 0 bytes, stdout SHA-256 `9ba98c94a33e39b9f050ffcb76d22de3b82dee818b21ccafb7f90f8a9d60e558` (0-byte diff)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25509263
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
