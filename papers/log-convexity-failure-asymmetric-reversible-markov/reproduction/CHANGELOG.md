# Changelog

## 1.0.0 (2027-01-01)
- Initial release sharpening the scope of Remark `rem:logconvex` in Szpankowski and Vaccaro (arXiv:2612.48381v1).
- Theorem 1: exact dichotomy for stationary two-state reversible Markov chains (symmetric chains preserve log-convexity; every asymmetric chain violates log-convexity for sufficiently large d, with exact cubic coefficient c_3(p,q) = -(p-q)^2/(6pq) and PSD witness certified at d=2).
- Theorem 2: two-sided 2-monotone screening sandwich, geometric k-th difference identity, and sequence-level dyadic staircase witness (process realizability and exact ~ C d^{-alpha} sharpness marked open).
- Theorem 3: exact order-1 Markov bidirectional identity T_bi(d) = 2T(d) - T(2d) and signed spectral measure criterion 2*nu({tau}) - nu({sqrt(tau)}) < 0.
- Remark on structural impossibility of T(d) = 0 for all d >= 1 with T_bi(d) > 0; prior three-coordinate XOR construction retracted and omitted.
- Theorem 4: masked-shift age-lead synergy lower bound V(d,2) >= 1 - H_b(q) > 0 = T(d) + T(d+1) for 2 <= d <= D-1.
- Standalone pure-integer verifier `verify_temporal_info.py` with dual-mode check and three negative self-tests.
