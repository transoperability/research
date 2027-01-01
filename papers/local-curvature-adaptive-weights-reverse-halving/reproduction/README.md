# Local-Curvature Adaptive Weights and Reverse-Halving Restarts Remove the Need for a Known Optimal Value

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.3` (January 1, 2027)  
**Primary references:** Yudin and Gasnikov, `arXiv:2612.00355v1` (November 30, 2026) and `arXiv:2612.45365v1` (December 28, 2026); Roulet and d'Aspremont, `arXiv:1702.03828` (2017).

## Contents

- `paper.pdf` — Typeset A4 manuscript (4 pages; exact count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source.
- `verify_lc_rh_agn.py` — Pure-integer Python 3 verifier (runs with no arguments from the top-level directory; no file writes or external calls).
- `verify_lc_rh_agn.c` — Companion C99 verifier (bundled; not executed in this revision).
- `verify_lc_rh_agn.lean` — Companion Lean 4 formalization (bundled; not compiled in this revision).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
python3 -I -B verify_lc_rh_agn.py
python3 -I -B -O verify_lc_rh_agn.py
```

Both commands exit `0`, emit zero bytes on stderr, and print identical stdout ending in `ALL_PASS_LC_RH_AGN`.

Negative controls:

```sh
python3 -I -B verify_lc_rh_agn.py --negative 1   # exits 1
python3 -I -B verify_lc_rh_agn.py --negative 2   # exits 1
python3 -I -B verify_lc_rh_agn.py --negative 3   # exits 1
python3 -I -B verify_lc_rh_agn.py --negative 4   # exits 1
```

Invalid flags or out-of-range `--negative` values exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25868318

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 104525 bytes, SHA-256 ee320c23ca1103b003a1a07be28ff75b31ff2eee406efe17b6c569e37d9a3266. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25875971
