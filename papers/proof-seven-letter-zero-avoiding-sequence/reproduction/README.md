# A proof of the seven-letter zero-avoiding sequence of Shallit and Shallit

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · https://b2agi.com · https://transoperability.org · ORCID 0009-0007-6512-3326)
- **Status:** Preprint (Version 1.0.0)
- **Date:** December 25, 2026
- **Primary reference:** Cora Shallit and Jeffrey Shallit, *A sequence over an integer alphabet of size 8 with all nonzero shifted Hankel determinants*, arXiv:2612.10148v3 [math.CO] (December 16, 2026), https://arxiv.org/abs/2612.10148

## Contents
- `paper/main.tex` — LaTeX source manuscript (clean 3-pass build: 0 errors, 0 warnings, 0 Overfull hbox, 0 undefined refs)
- `paper/main.pdf` — compiled PDF (5 pages)
- `verification/verify_shallit_2612_10148_postscript.py` — strict pure-integer Python verifier (`TOTAL_FNV1A_64: 8a7c7af186368a91`, `STATUS: PASS`)
- `verification/verify_shallit_2612_10148_postscript.c` — float-free ISO C99 verifier (`TOTAL_FNV1A_64: 8a7c7af186368a91`, `STATUS: PASS`)
- `verification/hk.py` — independent exact Bareiss determinant check for `s < 64, n <= 24` (`1,536` determinants)
- `verification/Shallit261210148SevenIntegerPostscript.lean` — zero-import Lean 4 finite congruence, anisotropy, and CRT matching proof script
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`

## Reproduction
```bash
python3 verification/hk.py 64 24
python3 verification/verify_shallit_2612_10148_postscript.py
cc -std=c99 -O2 -Wall -Wextra verification/verify_shallit_2612_10148_postscript.c -o /tmp/verify_lm28 && /tmp/verify_lm28
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618606
