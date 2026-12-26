# Changelog

## Version 1.0.0 (2026-12-16)
- Formulated $M_\pi^{\mathrm{reanch}}(k)$ allowing single-coordinate vertex re-anchoring prior to joint $S_{c_r+k}$ optimization.
- Proved monotonicity for all $k \ge 0$, soundness $b_w(G) \le c_r + \tau_{\mathrm{reanch}}^*$, and the complete 8-level pointwise dominance chain.
- Verified simultaneous 8-level strict separation ($3 < 7 < 11 < 12 < 15 < 16 < 17 < 18$) and exact tightness ($b_w(W_2) = 3$) via dual-mode pure-integer APSP cross-checks (`DIFF=0`, `CHECKS=6/6`).
