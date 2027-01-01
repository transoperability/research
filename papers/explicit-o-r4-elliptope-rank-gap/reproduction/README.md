# Elliptope Rank-Gap Instances: M(r)=Theta(r^2) and SDP Sharpness up to Delta=O(n^{1/3})

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.2` (January 1, 2027)  
**Concept DOI:** `10.5281/zenodo.25828086` (prior published version `1.0.1`: `10.5281/zenodo.25841081`)  
**Primary reference:** Z. Liu, B. Ma, and J. Zhang, *The Grothendieck landscape for a class of SDPs*, `arXiv:2612.40367v1` (December 24, 2026).

## Contents

- `paper.pdf` — Typeset A4 manuscript (exact page count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source.
- `verify_liu_ma_zhang_2612_40367.py` — Pure-integer Python 3 verifier (runs with no arguments from the top-level directory, zero file writes).
- `verify_liu_ma_zhang_2612_40367.c` — Companion ISO C99 verifier.
- `verify_liu_ma_zhang_2612_40367.lean` — Companion Lean 4 formalization (not executed in this environment; no Lean binary installed).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify_liu_ma_zhang_2612_40367.py
python3 -I -B -O verify_liu_ma_zhang_2612_40367.py
```

Both commands exit `0` and emit identical stdout ending in `ALL_CHECKS_PASS`. Each `--negative k` (`k = 1, 2, 3, 4`) exits `1` (`CHECK_FAILED`); invalid flags exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865082

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 146106 bytes, SHA-256 72de11f0c8461586ec224b77853d48f4528c61b8fd417bb7fca97f5a9573781b. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
