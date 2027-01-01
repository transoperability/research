# Quadratic Support Obstruction and Sharpened Check-Rank Bounds for Binary Triorthogonal Codes (v1.0.4)

Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)
Date: January 1, 2027
Concept DOI: `10.5281/zenodo.25733822`

## Contents
- `triorthogonal-rm-quadric-bounds-1.0.4.pdf` — full A4 manuscript (9 pages, SHA-256 `b281913b9c4e7da30f5682fa79ee1107c0dce32eb2053463100b452269115394`).
- `main.tex` — LaTeX source (SHA-256 `4a41e9037bfe13cd228363d06e19f6ce29f19c3a8dd8e7eb7f0736c0cf8cc3ea`).
- `verify_triorthogonal_bounds.py` — self-contained pure-integer Python verifier (no external dependencies; retains v1.0.2 header, byte-identical to v1.0.2 and v1.0.3).
- `verify_triorthogonal_bounds.c` — float-free ISO C99 cross-verifier producing bit-identical output (retains v1.0.2 header, byte-identical to v1.0.2 and v1.0.3).
- `triorthogonal_bounds.lean` — pure-`Init` Lean 4.35.0 formalization of the arithmetic cores of the 16 statements (geometric hypotheses enter as assumptions; not re-run locally in environments without Lean; retains v1.0.2 header, byte-identical to v1.0.2 and v1.0.3).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Quick Verification
Run from the top directory of the unpacked archive:

```sh
python3 -I verify_triorthogonal_bounds.py
python3 -O verify_triorthogonal_bounds.py
```

Both invocations take no arguments, exit with code `0`, and print the identical canonical report ending in `ALL_4_PARTS_VERIFIED PASS`.

Extended exhaustive Dickson-orbit check ($h=7$: 1,024 forms; $h=8$: 2,560 forms; both with and without $B^2L=0$):

```sh
python3 -I verify_triorthogonal_bounds.py --extended-dickson
```

Negative-control mutation tests (each exits with code `1`):

```sh
python3 -I verify_triorthogonal_bounds.py --negative 1
python3 -I verify_triorthogonal_bounds.py --negative 2
python3 -I verify_triorthogonal_bounds.py --negative 3
python3 -I verify_triorthogonal_bounds.py --negative 4
```

Optional ISO C99 cross-check:

```sh
gcc -std=c99 -Wall -Wextra -O2 -o verify_triorthogonal_bounds verify_triorthogonal_bounds.c
./verify_triorthogonal_bounds
```

Check file integrity:

```sh
sha256sum -c SHA256SUMS
```

## Notes
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25733822

Previous version (v1.0.3): https://doi.org/10.5281/zenodo.25742172

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25861585

## Final deposited PDF

The deposited file triorthogonal-rm-quadric-bounds-1.0.4.pdf was typeset again with its version DOI on page 1: 150918 bytes, SHA-256 b281913b9c4e7da30f5682fa79ee1107c0dce32eb2053463100b452269115394. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
