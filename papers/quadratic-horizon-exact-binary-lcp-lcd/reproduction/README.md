# Quadratic Horizon for Exact Binary LCP--LCD Gaps via Odd Cliques

Version 1.0.3 — January 2, 2027 (A4)

Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, `ORCID 0009-0007-6512-3326`, `www.transoperability.com`)

## Contents
- `lcp-lcd-quadratic-horizon-1.0.3.pdf` — compiled manuscript (A4, 9 pages)
- `lcp-lcd-quadratic-horizon-1.0.3.tex` — LaTeX source
- `verify_lcp_lcd_bounds.py` — exact integer pure-Python verifier (zero external dependencies; Parts 1--5 including `k=6..27` exhaustive LCP/interval checks and `k=6..14` direct-sum explicit gate)
- `verify_lcp_lcd_bounds.c` — float-free ISO C99 verifier (Parts 1--4 baseline)
- `lcp_lcd_quadratic_bounds.lean` — pure-`Init` Lean 4.35.0 formalization (16 theorems, included as source; not re-run in this build environment)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — release changelog
- `SHA256SUMS` — SHA-256 digests of all other files

## Quick Verification
Run from the extracted top directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -B -W error verify_lcp_lcd_bounds.py
python3 -O -I -B -W error verify_lcp_lcd_bounds.py
gcc -std=c99 -Wall -Wextra -O3 verify_lcp_lcd_bounds.c -o verify_c99 && ./verify_c99
```

Expected Python output ends in `ALL_5_PARTS_VERIFIED PASS` (identical under `-I` and `-O`). The ISO C99 verifier runs the Parts 1--4 baseline ending in `ALL_4_PARTS_VERIFIED PASS`. Negative controls `--negative 1` through `--negative 4` exit with status 1 in both Python and C99 (`--bogus` exits with status 2).

## SHA-256 Digests
- `lcp-lcd-quadratic-horizon-1.0.3.pdf`: `6f1b81a469fdc173f4a512d333b8507a91f12ee9b5b3be85ad61dacffb8042e7`
- `lcp-lcd-quadratic-horizon-1.0.3.tex`: `51d9940cd0122f24d3ae073ed65bf8228082184d96afea023e1da047e28adc6c`
- `verify_lcp_lcd_bounds.py`: `931956d16223f324b99cb9f06751ebbce4fd3597ba657600862d1f0ad13d143d`
- `verify_lcp_lcd_bounds.c`: `ae332a21a2d0c7188b43e05bd03222a8967fcdc2bf1d18095addc087ee7cd70b`
- `lcp_lcd_quadratic_bounds.lean`: `90b35b48c4768e7e2d0d23fa3b81023f703c96d25987ef90826d90408df724fc`

## Version Links
Concept DOI (all versions): https://doi.org/10.5281/zenodo.25732693

Previous version archive (v1.0.2): https://doi.org/10.5281/zenodo.25745273

Previous version archive (v1.0.1): https://doi.org/10.5281/zenodo.25737366

Previous version archive (v1.0.0): https://doi.org/10.5281/zenodo.25732694

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25877679

## Final deposited PDF

The deposited file lcp-lcd-quadratic-horizon-1.0.3.pdf was typeset again with its version DOI on page 1: 140146 bytes, SHA-256 6f1b81a469fdc173f4a512d333b8507a91f12ee9b5b3be85ad61dacffb8042e7. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
