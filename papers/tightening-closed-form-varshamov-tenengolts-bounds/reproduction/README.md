# Tightening Closed-Form Varshamov--Tenengolts Bounds Past the Positivity Wall

Version: 1.0.0 (January 1, 2027)
Author: Henry Chan Jung
B2AGI · TRANSOPERABILITY
ORCID 0009-0007-6512-3326
www.transoperability.com

## Contents
- `paper/main.pdf` — Compiled A4 manuscript.
- `paper/main.tex` — LaTeX source (reproducible with `SOURCE_DATE_EPOCH=1700000000 pdflatex`).
- `verify_chee_vu_vu_2612_50189_vt.py` — Pure-Python exact rational verifier (stdlib only, no floating point).
- `verify_chee_vu_vu_2612_50189_vt.c` — Float-free ISO C99 independent verifier matching Python stdout byte-for-byte.
- `verify_chee_vu_vu_2612_50189_vt.lean` — Bundled Lean 4 certificate file (verbatim; not re-compiled on this host).
- `CHANGELOG.md` — Release notes.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all archive files.

## Verification
From the top directory of this archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_chee_vu_vu_2612_50189_vt.py
python3 -I -B -O verify_chee_vu_vu_2612_50189_vt.py
```

To cross-check the ISO C99 verifier:

```bash
gcc -std=c99 -O2 -Wall -Wextra -o verify_c99 verify_chee_vu_vu_2612_50189_vt.c
./verify_c99 | diff - <(python3 -I -B verify_chee_vu_vu_2612_50189_vt.py)
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25863959

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 130907 bytes, SHA-256 dfb1be4e8c8b21e068d1e8326a6a653bb3764e0c6c43c3d02075fa18eb8288d8. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
