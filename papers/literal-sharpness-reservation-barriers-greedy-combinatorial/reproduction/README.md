# Literal Sharpness and Reservation Barriers for Greedy Combinatorial Auctions

Version: 1.0.2 (January 1, 2027)

Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID 0009-0007-6512-3326  
www.transoperability.com

## Contents
- `paper/main.pdf` — Compiled 5-page A4 manuscript.
- `paper/main.tex` — LaTeX source (reproducible with `SOURCE_DATE_EPOCH=1700000000 pdflatex`).
- `verify_eliaz_gonen_2612_35962_rat_menus_reservations.py` — Pure-Python exact integer verifier.
- `verify_eliaz_gonen_2612_35962_rat_menus_reservations.c` — Exact integer ISO C99 verifier matching Python stdout byte-for-byte.
- `verify_eliaz_gonen_2612_35962_rat_menus_reservations.lean` — Bundled Lean 4 certificate file (arithmetic fragments and `m = 4, 5` exhaustive checks; not a full formalization of Theorems 1–3; verbatim, not re-compiled in this release).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Verification
From the top directory of this archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_eliaz_gonen_2612_35962_rat_menus_reservations.py
python3 -I -B -O verify_eliaz_gonen_2612_35962_rat_menus_reservations.py
python3 -I -B verify_eliaz_gonen_2612_35962_rat_menus_reservations.py --negative 1
```

Invalid CLI flags, missing arguments, non-integer `--negative` arguments, and out-of-range `--negative` values exit with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25848830

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 134753 bytes, SHA-256 6ce6658b12fb1b16c2a5b5390261552a10be9c2b7caf97e1205a709444b43b72. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
