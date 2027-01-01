# The Exact r-Hued Mixing Threshold for K4-Minor-Free Graphs

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.0` (January 1, 2027)  
**Primary reference:** L. Liu and B. Wu, *$r$-Hued Coloring Reconfiguration Graphs for Sparse Graph Classes*, `arXiv:2612.46373v1` (December 29, 2026).

## Contents

- `paper.pdf` — Typeset A4 manuscript (exact page count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source (including TikZ diagram of `G_6**(nu)`).
- `verify_liu_wu_2612_46373_rhued.py` — Pure-integer Python 3 verifier (runs with no arguments from the top-level directory, zero file writes).
- `verify_liu_wu_2612_46373_rhued.c` — Companion ISO C99 verifier.
- `verify_liu_wu_2612_46373_rhued.lean` — Companion Lean 4 archival reference file (24 arithmetic theorems; not executed in this environment, no Lean binary installed).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify_liu_wu_2612_46373_rhued.py
python3 -I -B -O verify_liu_wu_2612_46373_rhued.py
```

Both commands exit `0` and emit identical stdout ending in `LIU_WU_2612_46373_ALL_PASS`. Each `--negative k` (`k = 1, 2, 3, 4`) exits `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865360

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 114211 bytes, SHA-256 c4ee973f5cf684246a5cd698bc1ba7509087fc143690a772178b4dcb1866fd63. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
