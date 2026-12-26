# Diameter-two families of permutations in the Ulam metric: a linear bound outside cylinders and balls

Version `1.0.0` (26 December 2026)  
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · b2agi.com · www.transoperability.com · www.transoperability.org · ORCID 0009-0007-6512-3326)  
License: CC-BY-4.0

## Contents

- `ulam-diameter-two-linear-bound-1.0.0.pdf` — compiled manuscript (7 pages, A4).
- `ulam-diameter-two-linear-bound-1.0.0.tex` — LaTeX source.
- `fig_bounds.pdf` — vector figure comparing diameter-two bounds and all-diameter constant reductions.
- `code/threshold_constants.py` — exact rational computation of `Theta'_d` (Proposition 1) and crossing points.
- `code/check_small_orders.py` — exhaustive small-order checks for diameter-two families (Proposition 3 and Corollary 4).
- `code/direct_count.c` — direct definition-level verification of Theorem 2 for small `n` without coding or reduction (i)–(v).
- `code/exceptional_census.c` — finite census of five-segment codes verifying step (v) of Theorem 2.
- `CITATION.cff` — citation metadata.
- `RUN_RECORD.txt` — commands and outputs recorded during verification.
- `SHA256SUMS` — SHA-256 manifest for all files in this directory.

## Reproducing the checks

```bash
python3 -I code/threshold_constants.py
python3 -I code/check_small_orders.py 7 7   # use 7 9 to extend through n=9
gcc -O2 -o /tmp/direct_count code/direct_count.c
for k in 5 6 7 8 9; do /tmp/direct_count $k; done
gcc -O2 -o /tmp/exceptional_census code/exceptional_census.c
/tmp/exceptional_census 3 3 0 1             # quick trial; full census: 7 5 0 1
```

## Notes

- No Lean or other formal proof-assistant certificate is included in this release.
- Theorem 2's bound `32n - 26` uses Lemmas 4.5 and 9.10 of K. Fathi's unrefereed preprint (`doi:10.5281/zenodo.25578744`); the weaker bound `84n - 21` uses only Lemma 3.6 of Sun, Zhao, and Ge (`arXiv:2612.40620v1`).
- Neither `32n - 26` nor `8n - 21` is claimed to be sharp for families; they are attained by the pair-based counting function `T(beta)` and exceptional count `e(beta)`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643150
