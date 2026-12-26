# A Smaller Graph with mu = 6 on Agarsky's Core

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- Websites: https://www.transoperability.com/ · https://www.transoperability.org/ · https://b2agi.com/
- Status: Preprint (Version 1.0.1)
- Date: December 25, 2026

## Overview
Keeping the exact 18-vertex, 26-edge core weights from Figure 1 of Ivan Agarsky, *Six longest paths with empty intersection* (`arXiv:2612.39454v1`, with `AJ = 16` and `BK = 16`), uniform shortening of all three pendant arms by `k` yields:
- `k = 0`: `|V| = 342`, `|E| = 350`, `L = 244`, `6` longest paths (`6` vertex sets), `mu = 6` (Agarsky's `G_1`).
- `k = 20`: `|V| = 282`, `|E| = 290`, `L = 204`, `6` longest paths (`6` vertex sets), `mu = 6`, `f = 1` (`d_6 >= 1/282`).
- `k = 21`: `|V| = 279`, `|E| = 287`, `L = 202`, `8` longest paths (`7` vertex sets), `mu = 6`, and `f = 1` on its six arm-to-arm paths (`d_6 >= 1/279`).
- `k = 22..47`: `2` longest paths (`1` vertex set), `L = 223 - k`, `mu = inf` (at `k = 22`: `|V| = 276`, `|E| = 284`, `L = 201`).

## Reproduction
```bash
# Cwd-independent verifier (works from package root or verification/)
python3 -I -B verification/verify_agarsky_arms.py
python3 -O -I -B verification/verify_agarsky_arms.py

# Standalone core-reduction checks and negative controls (mutate: all exit 1)
python3 -I -B verification/check_agarsky_arms.py
for m in 1 2 3 4 5; do python3 -I -B verification/check_agarsky_arms.py --mutate $m; done

# Independent strict ISO C99 brute-force enumerator (confirms |V|, |E|, L, total paths, longest-path count)
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/brute_all_simple_paths.c -o /tmp/brute_all_simple_paths
python3 -I -B verification/gen_agarsky_graph.py 0  | /tmp/brute_all_simple_paths
python3 -I -B verification/gen_agarsky_graph.py 20 | /tmp/brute_all_simple_paths
python3 -I -B verification/gen_agarsky_graph.py 21 | /tmp/brute_all_simple_paths
python3 -I -B verification/gen_agarsky_graph.py 22 | /tmp/brute_all_simple_paths
```
Note: `check_agarsky_arms.py` is the inherited core-reduction checker; sections 4--5 inside it test historical draft candidates outside the claims of this paper.

## License
Released for academic verification and reproduction.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617298

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628243
