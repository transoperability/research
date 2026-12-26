# Counterexamples, a Two-Phase Clamped Mechanism, and Sharper Lower Bounds for Differentially Private Facility Location

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: 0009-0007-6512-3326
Date: December 26, 2026
Version: 1.0.4 (displayed on PDF page 1 as Version 1.0.4)

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled A4 PDF (7 pages A4, 401,187 bytes candidate pdflatex build; v1.0.3 deposited PDF was 127,454 bytes vs. candidate pdflatex build 399,481 bytes, re-typeset with Tectonic/XeTeX for release).
- `code/verify_vadhan_2604_10443.py` — Pure-integer/rational Python 3 verifier (230 checks; `--negative 1|2` exit with code 1).
- `code/verify_vadhan_2604_10443.c` — C99 companion verifier (bit-identical stdout to Python; `--negative 1|2` exit with code 1).
- `code/check_independent_dp_facility.py` — Independent Python checker containing the corrected counterexamples `D_tight` and `D_mix` (`SWDIFF >= 0.108 m/eps` w.p. `>= 39/79`), clamping invariance, 1D convex Gibbs tail, Phase 1 tail cancellation, and the 2t-flip lower-bound pair (7,514 checks including small-epsilon and `(25, 2/25)` truncation boundary `D_mix` regression tests; `--mutate 1|2|3` exit with code 1; ~1 min on the build machine).
- `lean/vadhan_2604_10443_dp_facility_minimax.lean` — Lean 4 core file containing 16 integer-arithmetic lemmas (`thm01`–`thm16`, plus helper `iabs_nonneg`; only `thm08`–`thm10` are pointwise facts; no probability or differential privacy formalized).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -B code/verify_vadhan_2604_10443.py
gcc -std=c99 -O2 -Wall -Wextra -Werror -o verify_c code/verify_vadhan_2604_10443.c && ./verify_c
python3 -I -B code/check_independent_dp_facility.py
```

Both `verify_vadhan_2604_10443.py` and the compiled C99 binary output:

```text
SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880
```

## Notes

- Lean 4 was not installed in the build environment; the `.lean` file is preserved verbatim from the source archive.
- Page citations to Fish, Gonczarowski, Tang, and Vadhan (arXiv:2604.10443v1, FORC 2026) use PDF page numbers (printed = PDF - 1).
- Concept DOI: https://doi.org/10.5281/zenodo.25586227 (prev. v1.0.3: https://doi.org/10.5281/zenodo.25628048).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640988
