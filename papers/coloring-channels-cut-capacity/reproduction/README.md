# Bipartite Cut-Deletion Bounds, Balanced Block Coverings, and Asymptotic Capacity of Coloring Channel Sequences in the Intermediate Regime (v1.0.1)

## Contents

- `paper/main.pdf`, `paper/main.tex`: Manuscript PDF and LaTeX source
- `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py`: Read-only integer-only Python 3 verifier
- `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c`: Float-free ISO C99 verifier
- `verification/ip.py`: Brute-force check of $\mu_{K_{r,q-r}}(z) = (1-z)^{q-r} + (1-z)^r - 1$ for $q \le 10$ and $q=20$ values
- `formal/YuGeSchwartz261229650ColoringChannelsCutCapacity.lean`: Zero-import Lean 4 formalization (cut inequality, constant hierarchy, Bernoulli criterion, and $q=20$ polynomial inequalities only)
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`

## Quick Replay

```bash
python3 -I -S -B -W error verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py
python3 -I -S -B -O -W error verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py
python3 -I -B verification/ip.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25615336 (v1.0.0: https://doi.org/10.5281/zenodo.25615337)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628659
