# In-Tour Delay, Optimal Batch Size, and Finite-Rider Capacity in Fixed-Tour Meal-Delivery Batching

Follow-up study (`SELF-25021820-H1`, `1.0.0`) extending the baseline fixed-tour meal-delivery batching note (`doi:10.5281/zenodo.25078528`, Concept DOI `10.5281/zenodo.25021820`).

## Contents
- `paper/main.tex`: LaTeX source of the manuscript.
- `paper/main.pdf`: Deterministic compiled PDF (`SOURCE_DATE_EPOCH=1797312000`).
- `verification/verify.py`: Pure-rational (`fractions.Fraction`) exact verifier with AST purity (`float=0, assert=0, div=0, floordiv=0, eval_exec=0`).
- `verification/expected.txt`: Expected output from `verify.py`.
- `SHA256SUMS`: SHA-256 checksums for all release files.

## Verification
```bash
shasum -a 256 -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421568
