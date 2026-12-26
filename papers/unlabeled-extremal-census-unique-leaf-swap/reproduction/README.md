# Unlabeled Extremal Census and Unique Leaf-Swap Ambiguity at (n_min(c), e_min(c)) for c in {4, 5, 6}

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ | https://www.transoperability.org/
Predecessor paper (concept DOI): 10.5281/zenodo.24763403

## Summary

This package classifies all unlabeled extremal graphs `G` obtained by forgetting the inflated support `A` across the 35 marked extremal graphs `(G, A)` at `(n_min(c), e_min(c))` for `c in {4, 5, 6}`:

- `c = 6, (n, e) = (10, 10)`: `3` marked -> `3` unlabeled (all rigid; `|Aut|` in `{1:2, 2:1}`).
- `c = 5, (n, e) = (11, 11)`: `2` marked -> `2` unlabeled (all rigid; `|Aut|` in `{2:2}`).
- `c = 4, (n, e) = (12, 13)`: `30` marked -> `29` unlabeled (`28` rigid + `1` unique ambiguous graph `G*_{12,13}` with `|Aut|=2` and explicit leaf-color swap isomorphism `phi`).
- Zero unlabeled graphs across `c in {4, 5, 6}` admit multiple valid degree multisets `D` (zero profile switching).

## Contents

- `main.tex`: LaTeX manuscript source.
- `main.pdf`: Compiled A4 PDF (`pdflatex`).
- `verify_h118.py`: Pure-integer exact isomorphism and automorphism verifier (no assertion statements, zero `float` calls).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksums of the package files.

## Reproduction

```bash
python3 -I -S -B verify_h118.py
python3 -I -B -O verify_h118.py
```

Both modes produce byte-identical output ending with `checks=15 errors=0` and `STATUS=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25447732
