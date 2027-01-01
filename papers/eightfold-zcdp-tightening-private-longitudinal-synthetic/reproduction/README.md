# Eightfold zCDP Tightening for Private Longitudinal Synthetic Data

Version: 1.0.0 (January 1, 2027)

Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID 0009-0007-6512-3326  
www.transoperability.com

## Contents
- `paper/main.pdf` — Compiled A4 manuscript.
- `paper/main.tex` — LaTeX source (reproducible with `SOURCE_DATE_EPOCH=1700000000 pdflatex`).
- `verify_henzinger_2612_48806_private_longitudinal.py` — Exact-integer pure-Python verifier.
- `verify_henzinger_2612_48806_private_longitudinal.c` — Exact-integer ISO C99 verifier matching Python stdout byte-for-byte.
- `henzinger_2612_48806_private_longitudinal_formal.lean` — Bundled Lean 4.35.0 certificate file (22 arithmetic/combinatorial lemmas; included verbatim, not re-compiled in this build environment).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Verification
From the top directory of this archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_henzinger_2612_48806_private_longitudinal.py
python3 -I -B -O verify_henzinger_2612_48806_private_longitudinal.py
python3 -I -B verify_henzinger_2612_48806_private_longitudinal.py --negative 1
```

To compile and run the ISO C99 verifier:

```bash
gcc -std=c99 -Wall -Wextra -Werror -pedantic -O3 verify_henzinger_2612_48806_private_longitudinal.c -o verify_c
./verify_c
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865816

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 141332 bytes, SHA-256 8775aedd09d6fc5ca590ce994fc89a2b6fc34b23c1244cec2ef241b30965a088. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
