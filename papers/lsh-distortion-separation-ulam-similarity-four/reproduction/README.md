# LSH Distortion Separation for Ulam Similarity on Four-Element Permutations

Version: 1.0.4 (January 1, 2027)
Author: Henry Chan Jung
B2AGI · TRANSOPERABILITY
ORCID 0009-0007-6512-3326
www.transoperability.com

## Contents
- `paper/main.pdf` — Compiled 7-page A4 manuscript.
- `paper/main.tex` — LaTeX source (reproducible with `SOURCE_DATE_EPOCH=1700000000 pdflatex`).
- `verify_yang_2612_40672_exact.py` — Pure-Python exact rational verifier (stdlib only, no floating point, no file writes).
- `verify_yang_2612_40672_c99.c` — Float-free ISO C99 independent verifier matching Python stdout byte-for-byte.
- `yang_2612_40672_certificates.lean` — Bundled Lean 4 certificate file (verbatim; not re-compiled in this release).
- `CHANGELOG.md` — Release notes.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all archive files.

## Verification
From the top directory of this archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_yang_2612_40672_exact.py
python3 -I -B -O verify_yang_2612_40672_exact.py
python3 -I -B verify_yang_2612_40672_exact.py --negative 1
```

Each `--negative k` (`k = 1, 2, 3, 4`) tests a falsified mutant and exits with status 1. Invalid flags or out-of-range `--negative` values exit with status 2.

To cross-check the C99 verifier:

```bash
gcc -std=c99 -O2 -Wall -Wextra -Wno-maybe-uninitialized -o /tmp/verify_c99 verify_yang_2612_40672_c99.c
/tmp/verify_c99 | diff - <(python3 -I -B verify_yang_2612_40672_exact.py)
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25857206

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 125725 bytes, SHA-256 3b108b979fe16a2deb68f897f537a344b765b166a4f42d71727463ee6924a4f1. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
