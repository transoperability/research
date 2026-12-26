# Run Record (v1.0.2)

- Environment: Python 3 stdlib only (`-I -B` and `-I -B -O`, 0-byte diff).
- Command: `python3 -I -B -O verification/verify_bound_magic_v1.py`
- Results:
  - `|Cl(2)| = 11520`, `|STAB_2| = 60`
  - `PPT_2`: 4 orbits `[15, 45, 72, 120]` = 252 vertices (`412` edges)
  - `STAB_2^o`: 8 orbits `[192, 240, 1920, 2304, 2304, 3840, 5760, 5760]` = 22,320 facets (`2154` edges)
  - Exact `Z[i]` PSD check: 89,280 pairs PASS (`neg=0`, `tight=44352`)
  - Boundary decomposition check: rank-6 `PPT_2` 72-orbit output = `(sigma_1 + sigma_2 + sigma_3)/3` on 240-orbit facet (`y.c = 1`) PASS
  - Positive check (`n=1` H-axis parity threshold): PASS
  - Boundary checks (Holevo-Werner CP non-PPT & PT non-CP `1968` violations each; 240-orbit `|act|=33` closure): PASS
