# MOD22528399544939174411840147874772641-TRICOSIC

Exact $3$-adic verification and manuscript package for the second level of the tricosic window
($m = 23$) at precision $3^{72} = 22528399544939174411840147874772641$ ($M_D = 3^{69}$, $\bmod\ 9$),
using the division-free $3$-adic polynomial shift-lifting engine at $B = 3^{15} = 14348907$.

## Reproduction

```bash
python3 -I -B verification/verify_mod22528399544939174411840147874772641_tricosic.py
python3 -I -B -O verification/verify_mod22528399544939174411840147874772641_tricosic.py
```

Both modes print `passed=67 failed=0` with exit code `0` and identical output.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540803
