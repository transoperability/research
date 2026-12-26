# The Universal Odd-Redundancy Case-2 Subspace-Rigidity Wall, Sharp Sieve-Functional Exclusion at Redundancy 13, and the Non-Monotone Threshold Window at Redundancy 14

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID**: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: 1.0.2 (2026-12-22)
- **DOI**: `doi:10.5281/zenodo.25509263` (pending archival assignment)
- **Previous version**: https://doi.org/10.5281/zenodo.25398094 (v1.0.1)

## Contents
- `paper/main.tex` — Complete self-contained LaTeX source (including inline TikZ Figure 1).
- `paper/main.pdf` — Compiled A4 manuscript (7 pages, 475950 bytes, SHA-256 `83d7a91f6603ca12e3ddc9f9ba0ca83898cbf67a3268dbf350cab0c328e4d341`, 0 warnings, 0 overfull boxes).
- `verification/verify_wall_r13_r14.py` — Pure-integer, zero-division, argument-free, read-only verification script (SHA-256 `0631c7bedabbeb2b5214b375defc4eb6b7a798dc4a442043f18e8332df0ca5b5`).
- `RUN_RECORD.md` — Build and dual-mode verification record.
- `CITATION.cff`, `CHANGELOG.md`, `LICENSE`, `SHA256SUMS.txt`.

## Exact Independent Verification
Run from the archive root (Python 3.9+, standard library only):
```bash
python3 -I -S -B verification/verify_wall_r13_r14.py
python3 -I -S -B -O verification/verify_wall_r13_r14.py
```
Expected final line: `ALL_CHECKS_PASSED` (identical stdout SHA-256 `9ba98c94a33e39b9f050ffcb76d22de3b82dee818b21ccafb7f90f8a9d60e558` in both modes, zero floating-point operations, zero `/` or `//`, zero `assert`, zero file I/O).

## Checksum Verification
```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509263
