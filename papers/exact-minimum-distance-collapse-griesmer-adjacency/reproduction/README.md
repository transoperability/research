# Exact Minimum-Distance Collapse and Griesmer--Adjacency Plateaus for Circular Mixed-Erasure Codes (v1.0.3)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com/`, `https://www.transoperability.org/`)
- **Version:** `1.0.3` (25 December 2026)
- **Concept DOI:** `10.5281/zenodo.25308929` (this paper)
- **Previous version:** `10.5281/zenodo.25601853` (v1.0.2; prior v1.0.1 `10.5281/zenodo.25547702`, v1.0.0 `10.5281/zenodo.25308930`)
- **Baseline ($t = 2$) Concept DOI:** `10.5281/zenodo.24880932` (baseline v1.0.1 `10.5281/zenodo.24985554`)

## Summary

Studies a binary block-code analogue of mixed-erasure codes (inspired by Bhatnagar, Chakraborty, and Kumar, arXiv:2405.06621, without sliding-window delay constraints) for arbitrary $t \ge 1$:
1. **Universal $d_{\min} \ge t+2$ collapse & $r \le t+1$ barrier:** $n_{\max}^{(t)}(r) = r$ for $1 \le r \le t+1$ (trivial code $k=0$, $n=r$ admitted by convention).
2. **Universal Griesmer--adjacency plateau:** $n_{\max}^{(t)}(r) = r+1$ for all $t+2 \le r \le t+1+\lceil t/2 \rceil$, realized by $[r+1,1,r+1]$.
3. **Post-plateau escape:** Equal-block $[3m, 2, 2m]$ Plotkin codes ($m = \lceil (t+3)/2 \rceil$) yield $n_{\max}^{(t)}(3m-2) \ge 3m$; unequal-block $[t+3+\lceil (t+3)/2 \rceil, 2, t+3]$ codes yield $n_{\max}^{(t)}(r_{\mathrm{esc}}) \ge r_{\mathrm{esc}}+2$ at $r_{\mathrm{esc}} = t+1+\lceil (t+3)/2 \rceil$ (one step above $r_0$ for odd $t$, two steps above for even $t$). For even $t \ge 8$, $n_{\max}^{(t)}(r_0+1) = r_0+2$.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify.py
python3 -I -S -B -O -W error verification/verify.py
python3 -I -S -B -W error verification/verify.py --negative 1   # expects exit 1
python3 -I -S -B -W error verification/verify.py --negative 2   # expects exit 1
```

Both standard and `-O` runs produce identical stdout with empty stderr (`CIRCULAR_GENERAL_T_PASS rep=8 plateau=30 t1_ex=1 t1_k4=1 t2_caps7=120 t2_k4_caps=15 plotkin=8 unequal=10`).

Concept DOI: https://doi.org/10.5281/zenodo.25308929

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628977
