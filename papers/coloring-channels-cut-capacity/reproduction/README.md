# Bipartite Cut-Deletion Bounds, Balanced Block Coverings, and Asymptotic Capacity of Coloring Channel Sequences in the Intermediate Regime (v1.0.6)

Keywords: coloring channels, independence polynomial, bipartite cut deletion, balanced bipartite block covering, Lambert W, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `paper/main.pdf`, `paper/main.tex`: Manuscript PDF (8 pp. A4, 148,991 B, SHA-256 `b0ec1782ea0b632bf67a0418fbba8bad3840e5aea7fbe627b13ded79444fa47d`) and LaTeX source (33,881 B, SHA-256 `b3c2d6ac76e5e2d3289a55c52764f37c89847df214a3df6629a384925c8374f5`)
- `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py`: Read-only integer-only Python 3 verifier (includes completed 12-channel explicit core-one family Suite B certificate and Bernstein positivity check)
- `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c`: Float-free ISO C99 verifier (matching Python stdout and `TOTAL_FNV1A_64=9ade8f994151ab94` bit-for-bit)
- `verification/ip.py`: Brute-force check of $\mu_{K_{r,q-r}}(z) = (1-z)^{q-r} + (1-z)^r - 1$ for $q \le 10$ and $q=20$ values
- `formal/YuGeSchwartz261229650ColoringChannelsCutCapacity.lean`: Zero-import Lean 4 formalization (`thm12_protein_q20_k5_t12_separation` covers the proxy inequalities only; does not formalize the asymptotic theorems or Suite A)
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`

## Quick Replay

```bash
python3 -I -S -B -W error verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py
python3 -I -S -B -O -W error verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py
cc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c -o /tmp/v_c99 && /tmp/v_c99
python3 -I -B verification/ip.py
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25615336 (previous versions: v1.0.5 https://doi.org/10.5281/zenodo.25773911, v1.0.4 https://doi.org/10.5281/zenodo.25736085, v1.0.3 https://doi.org/10.5281/zenodo.25695632, v1.0.2 https://doi.org/10.5281/zenodo.25685981, v1.0.1 https://doi.org/10.5281/zenodo.25628659, v1.0.0 https://doi.org/10.5281/zenodo.25615337)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25872457
