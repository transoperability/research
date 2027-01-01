# Simplex Sections in Dimensions Five and Six: Supremum 9/8

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.2` (January 1, 2027)  
**Primary reference:** Jean-Luc Marichal, *Slices and sections of simplices: formulas, history, and the state of the art*, `arXiv:2612.27755v1` (December 17, 2026).

## Contents

- `paper.pdf` — Typeset A4 manuscript (6 pages; exact count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source (including TikZ plot of `M(z | 0,1,2,3,5,11)`).
- `verify_marichal_simplex_sections.py` — Pure-integer Python 3 verifier (runs with no arguments from the top-level directory).
- `verify_marichal_simplex_sections.c` — Companion C99 verifier (bundled; not executed in this revision).
- `verify_marichal_simplex_sections.lean` — Companion Lean 4 formalization (bundled; not compiled in this revision).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
python3 -I -B verify_marichal_simplex_sections.py
python3 -I -B -O verify_marichal_simplex_sections.py
```

Both commands exit `0`, emit zero bytes to stderr, and emit identical stdout beginning with `MARICHAL_2612_27755_VERIFICATION=PASS`. Negative controls `--negative 1` through `--negative 4` each exit `1`; invalid flags or out-of-range arguments exit `2`.

**Scope note:** Finite integer-grid checks in the Python verifier certify exact rational values, the 5-digit integer bracket (`+307387271680` / `-5492237471305`), the `Beta(3,4)` benchmark values (`15/16`, `648/625`), exact-knot witnesses, and the boundary-interval counterexample `(0,2,9,10,20,21)`. They do not prove analytic collapse, Minkowski realizability, non-attainment of `9/8`, or symbolic generality of the polynomial identities.

Zenodo concept/record reference: https://doi.org/10.5281/zenodo.25828143 (review candidate; public posting pending review).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25851073

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 139069 bytes, SHA-256 572d2892ac176a69a6d7d28d3e452afdf30ee35226ee930a97e1d15aeed89e18. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
