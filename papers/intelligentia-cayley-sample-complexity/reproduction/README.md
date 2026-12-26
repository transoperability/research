# Hamming distances and uniform sampling for group isotopes of orders 3, 4, and 5

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/CayleySampleComplexity.lean`
- `verification/lean_scope.md`
- `verification/verify_cayley_completion_20261203.py`
- `verification/verify_klein_intercalates_20261203.py`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/CayleySampleComplexity.lean`
- `python3 -I -B -O verification/verify_cayley_completion_20261203.py`
- `python3 -I -B -O verification/verify_klein_intercalates_20261203.py`
