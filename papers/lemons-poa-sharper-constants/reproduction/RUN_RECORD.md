# Run record — version 1.0.1, 25 December 2026

| Step | Result | Output / Details |
| --- | --- | --- |
| `python3 -I -S -B -W error verification/verify_lemons_poa.py` | PASS (`rc=0`, `stderr=0B`) | `LEMONS_POA_PASS checks=13 fails=0 grid=400 affine_gain=[1.2615,2.4495] ro_witness_g2=80:23 e_lo=2.718281 s3_lo=1.732050` |
| `python3 -I -S -B -W error -O verification/verify_lemons_poa.py` | PASS (`rc=0`, `stderr=0B`, `diff=0`) | Byte-identical stdout vs. `-I -S -B -W error` (stdout SHA-256 `8a2fa388abd57b309e3913520d55523b3a740875839025f39c08a1d90af55bdf`) |
| `python3 -I -S -B -W error verification/verify_lemons_poa.py --negative` | PASS (`rc=1`) | Real math mutation (squared gain ratio cap lowered from 6 to 5) triggers `FAIL: T4_AFFINE_400_POINT_GRID_UPPER_SQRT6` |
| `pdflatex main.tex` (3 passes) | PASS (`rc=0`) | 0 errors, 0 warnings, 0 overfull boxes, 10 pages A4, 358922 bytes |
| `certificates/lemons_poa_certificates.lean` | Unchanged from v1.0.0 | 13 theorems, zero `sorry` tokens confirmed by text inspection; Lean compiler not installed in this build environment |

SHA-256 digests:
- `paper/main.pdf`: `85bc656e545edce55645d7244e004b2405418f54f584f6ac334d3610442f8f38`
- `verification/verify_lemons_poa.py`: `4d1f27ae9cecb9f21398f670f775582af3481f871c5a7c1708de52c623ef6e17`
- `certificates/lemons_poa_certificates.lean`: `5ae392292d29c5bfa5437c14f704f0df1425219ae9f2cb19455acbe5f6ddb8c0`

## Verifier scope
`verification/verify_lemons_poa.py` verifies: (i) $\phi(p)$ series lower brackets and $\phi(p)\le p/(2-p)$ at 7 values of $p$; (ii) discrete uniform Gini/SD ratios ($N=2\dots 30$) and exact $\mathrm{Unif}[0,1]$, $\mathrm{Exp}(1)$ values; (iii) multiplicative gain $(2,4]$ and Table 1 rounded-down lower bounds at $p=1/10, 1/4$; (iv) $Q(\alpha,\rho)$ SOS identities, boundary equalities, and 400-point $(\pi^-,\rho)$ grid bounds $(\sqrt{3/2},\sqrt{6}]$; (v) $\rho=0$ Jensen polynomial and crossover bracket $\pi^-\in(0.3060,0.3061)$; (vi) random-offerer coupled dominance, witness $G^2=80/23>347/100$, and $\sqrt{6}$ cap; (vii) exact rational intervals for $X_5=(\mathrm{Exp}(1)\mid\mathrm{Exp}(1)\le 5)$ at $p\in\{1/10,1/2,9/10\}$; (viii) two-point convex-order global minimum at $t=\ln 2$ and ratio $3.32197\times$; and (ix) parallelogram separation ratio squared $>88$. Theorem 5 (extremal market) is analytic and is not numerically verified by the script.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25617797
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
