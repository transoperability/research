# Walks between complementary fair bisections of a necklace with k+1 cuts

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID 0009-0007-6512-3326)
Release edition: Version 1.0.1 (reproduction archive)

## Contents

- `paper.pdf` — Compiled preprint (A4).
- `paper.tex` — LaTeX source of the preprint.
- `verify_necklace_walks.py` — Pure Python 3 standard-library exact-arithmetic verifier (read and print only; integers and `fractions.Fraction`). Checks 896 canonical necklaces (`k=2, n<=12` and `k=3,4, n=8`).
- `raw/verify_necklace_walks.c` — Float-free ISO C99 verifier (bitmask arithmetic). Checks 2,796 canonical necklaces (`k=2, n<=14` only).
- `raw/NecklaceWalksProof.lean` — Pure `Init` Lean 4 formalization of the discrete and structural lemmas (Lemmas 2–4, final gluing step of Theorem 1 given a constant component map, Hamming-distance part of Theorem 2, and interior `c^4` flip-cost bound in Theorem 3; does not formalize Borsuk-Ulam).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Summary of changes from v1.0.0 to v1.0.1.
- `SHA256SUMS` — SHA-256 checksums for all files in this directory except `SHA256SUMS` itself.

## Reproduction

```bash
python3 -I -S -B -W error verify_necklace_walks.py
python3 -I -S -B -O -W error verify_necklace_walks.py
python3 -I -S -B verify_necklace_walks.py --negative   # expected exit code 1

gcc -O3 -std=c99 -Wall -Wextra -o /tmp/verify_nw raw/verify_necklace_walks.c
/tmp/verify_nw
/tmp/verify_nw --negative                              # expected exit code 1
```

Concept DOI: https://doi.org/10.5281/zenodo.25547556 (prior version 1.0.0: https://doi.org/10.5281/zenodo.25547557)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617257
