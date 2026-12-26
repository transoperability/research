# Zero-Amplification Non-Abelian Wreath-Product QFT and the Exact Adjacent-Transposition Depth of `Move` (v1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
Date: 18 December 2026

## Contents
- `paper/main.tex` — LaTeX source manuscript (7 pages, US Letter).
- `paper/main.pdf` — Compiled PDF (378,726 bytes, SHA-256 `c6a9d126a5642b672be7754c5b06d7a1e49a463430a2b55c803f2038024dcff1`).
- `verification/verify_nonabelian_wreath_qft_and_move_depth_addendum.py` — Pure standard-library exact rational verifier (`fractions` + `sys` only; zero floating-point operations; `499/499 PASS`).
- `lean/NonAbelianWreathQFTAndMoveDepthAddendum.lean` — Companion pure-`Init` Lean 4 formalization (`9/9` theorems, zero `sorryAx`, externally certified).
- `RUN_RECORD.txt` — Build and verification record.
- `SHA256SUMS` — Cryptographic checksums for all packaged files.

## Reproduction
```bash
python3 -I -B verification/verify_nonabelian_wreath_qft_and_move_depth_addendum.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25406556
