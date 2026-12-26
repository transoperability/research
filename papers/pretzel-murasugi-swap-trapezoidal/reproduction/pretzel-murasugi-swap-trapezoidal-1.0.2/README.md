# Which Crossing Swaps Keep the Alexander Polynomial Trapezoidal? Murasugi Sums of Odd Pretzel Links

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** 0009-0007-6512-3326
**Websites:** b2agi.com · www.transoperability.com · www.transoperability.org
**Version:** 1.0.2 (December 26, 2026)

## Contents

- `paper/main.pdf` — Typeset manuscript (8 pp. A4).
- `paper/main.tex` — LaTeX source (`T1` / `lmodern`).
- `verification/verify_swap_trapezoidal.py` — Pure standard-library Python exact verifier (uniform-sign check replacing termwise `abs` in the 4x4 determinant, enforcing `>= 4` good swaps).
- `verification/verify_swap_trapezoidal.c` — Independent C99 exact verifier (uniform-sign check, byte-identical output to Python, enforcing `>= 4` good swaps).
- `verification/independent_check.py` — Extended parameter verification (odd pretzel tuples through 9, alternating 3-braids through length 6, random acute determinant-pairing checks; prints flushed milestone tokens in real time; full run can take > 280 s depending on CPU).
- `verification/SwapTrapezoidal.lean` — Lean 4 proof file bundled verbatim from the source archive (not re-compiled here; theorems T01–T05 cover the recurrence and unimodality of `P_n`, T06–T08 are integer identities/bounds, T09–T10 are two-line sign arguments; nothing connects to knots or Alexander polynomials).
- `CITATION.cff` — Citation metadata (no unminted version DOI).
- `CHANGELOG.md` — Version history and delta summary.
- `RUN_RECORD.md` — Exact verification commands, outputs, and checksums.
- `SHA256SUMS` — SHA-256 manifest of all files in this archive with top-level folder prefix.

## Reproducing the Verification

```bash
python3 -I -S -B -W error verification/verify_swap_trapezoidal.py
python3 -I -S -B -O -W error verification/verify_swap_trapezoidal.py
gcc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_swap_trapezoidal.c -o /tmp/verify_swap_trapezoidal
/tmp/verify_swap_trapezoidal
```

Negative self-tests (`--negative 1` through `--negative 4`) exit with status `1`; invalid arguments (`--bogus`) exit with status `2`.

Concept DOI: `10.5281/zenodo.25643446`
Previous version (1.0.1): `10.5281/zenodo.25645315`
Earlier version (1.0.0): `10.5281/zenodo.25643447`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646580
