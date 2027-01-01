# Degree-35 Annihilators and Covering-Code Bounds for the Simplicity Stream Cipher

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.0` (January 1, 2027)  
**Primary reference:** A. Guimarães, C. Li, and P. Méaux, *Simplicity: A Filtered LFSR Stream Cipher for Hybrid Homomorphic Encryption*, `arXiv:2612.49159v1` (December 30, 2026).

## Contents

- `paper.pdf` — Typeset A4 manuscript (exact page count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source.
- `verify_simplicity_hhe_bounds.py` — Pure-integer Python 3 verifier (runs with no arguments from the top-level directory, zero file writes).
- `verify_simplicity_hhe_bounds.c` — Companion ISO C99 verifier.
- `SimplicityHHEBounds.lean` — Companion Lean 4 formalization (not executed in this environment; no Lean binary installed).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify_simplicity_hhe_bounds.py
python3 -I -B -O verify_simplicity_hhe_bounds.py
```

Both commands exit `0` and emit identical stdout ending in `PASS_ALL SIMPLICITY_HHE_BOUNDS THM1=7/7 THM2=PASS THM3=5/5 THM4=PASS`. Each `--negative k` (`k = 1, 2, 3, 4`) exits `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856781

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 140167 bytes, SHA-256 04165929df93fddb94a06c6132469225399196885aa99332301ea5e0eac9f471. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
