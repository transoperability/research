# Changelog

## [1.0.0] - 2026-12-16
### Added
- Defined pipelined ball-and-path cover operator $M_\pi^{\mathrm{pipe}}(\tau)$ in `paper/main.tex`.
- Proved monotonicity, pointwise dominance $M_\pi^{\mathrm{pipe}}(\tau) \le M_\pi^{\mathrm{hyb}}(\tau) \le M_\pi^{\mathrm{tree}}(\tau) \le H_\pi(\tau)$, and soundness $b_w(G) \le c_r + \tau_{\mathrm{pipe}}^*$.
- Implemented pure-integer AST-safe verifier `verification/verify.py` (`14/14` checks, `DIFF=0`) with witnesses W1--W3 and 6-instance dual-star sweep.
