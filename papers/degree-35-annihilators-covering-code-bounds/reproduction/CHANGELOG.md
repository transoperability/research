# Changelog

## 1.0.0 (January 1, 2027)
- Initial release candidate manuscript addressing `arXiv:2612.49159v1` (*Simplicity: A Filtered LFSR Stream Cipher for Hybrid Homomorphic Encryption*, A. Guimarães, C. Li, and P. Méaux, December 30, 2026):
  - Theorem 1: 14 explicit linearly independent degree-<=35 annihilators on `(400, 99, 24, 31)` certifying `AI(f) in [25, 35]` (lower bound 25 from Proposition 3; 35 is the symmetric-basis minimum, not a general AI equality proof; odd-`r` condition and block-disjoint support stated explicitly).
  - Theorem 2: Universal `1.9088x` opposite-slice Krawtchouk extremal penalty reduction in Proposition 4 and even-weight Walsh vanishing exclusively under `P_k = id`.
  - Theorem 3: Exact closed-form reconstruction moments for general covering radius `rho >= 1` and dual diagnosis for Table 2 row `n = 10` (`77.8125` at `ell = 54` vs. printed `77.85` matching `ell = 53`).
  - Theorem 4: Asymptotic `2^{N/t}` invariance, strict monotonicity of `c_rho -> 1/e`, exact `rho = 3` sphere-covering floors `(74, 185, 587)`, Golay `[23, 11; 3]`, and ADS `rho <= 3` Pareto points at `t = 48, 60, 75`.
  - Includes dual-mode pure-integer Python 3 verifier, byte-identical ISO C99 verifier, and bundled Lean 4 formalization.
