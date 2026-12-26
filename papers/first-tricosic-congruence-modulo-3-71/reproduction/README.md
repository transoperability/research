# MOD7509466514979724803946715958257547-TRICOSIC

Exact $3$-adic verification and manuscript package for the first level of the tricosic window
($m = 23$) at precision $3^{71} = 7509466514979724803946715958257547$ ($M_D = 3^{68}$, $\bmod\ 3$),
using the division-free $3$-adic polynomial shift-lifting engine at $B = 3^{15} = 14348907$.

## Reproduction

```bash
python3 -I -B verification/verify_mod7509466514979724803946715958257547_tricosic.py
python3 -I -B -O verification/verify_mod7509466514979724803946715958257547_tricosic.py
```

Both modes print `passed=65 failed=0` with exit code `0` and identical output (including
`T_div27_all_k` and `y_minus_gamma_div27_all_k` divisibility-by-27 checks for all `0 <= k < 120`).

### Negative-Control Mutants

```bash
python3 -I -B verification/verify_mod7509466514979724803946715958257547_tricosic.py --mutate 1
python3 -I -B verification/verify_mod7509466514979724803946715958257547_tricosic.py --mutate 2
python3 -I -B verification/verify_mod7509466514979724803946715958257547_tricosic.py --mutate 3
```

Each `--mutate` run exits with code `1` (`passed=64 failed=1`). Unknown CLI arguments exit with code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25542866 (previous v1.0.0: https://doi.org/10.5281/zenodo.25542867)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612850
