# Changelog

## 1.0.0 (2026-12-15, EXTERNAL_RELEASE: HOLD)

- Generalized the triple-lens critical-curve nesting bounds of `SELF-24729917` (`1.0.1`) to arbitrary $N \ge 2$ point-mass lenses (Theorem 1: $P \le N-2$, $2\sum P_i + k \le 2N-2$, $k \le \lfloor(2N-2)/3\rfloor$, $d \le N-1$, $d_{\mathrm{pole}} \le N-2$).
- Proved sharpness of every bound for all $N \ge 2$ and enumerated all non-isomorphic admissible signed nesting trees for $N=1,\dots,5$: $1, 6, 24, 100, 425$ (Theorem 2, Table 1).
- Added pure-integer verifier `verification/verify_release.py`.
