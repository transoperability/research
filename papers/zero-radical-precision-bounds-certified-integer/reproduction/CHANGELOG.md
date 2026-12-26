# Changelog

## 1.0.0 (2026-12-19)
- Fixed a symbolic arithmetic typo in Theorem 1(3) (p. 1) and Proof of Theorem 1(3) (p. 2): corrected $v_{2\mathrm{pt}}^R$ at $d = \frac{2}{3}R$ from $\frac{3}{10}R^2$ to $\frac{1}{2}R^2$, matching the exact identity $R^2 d/(2R-d)$ and the `CRIT_JOIN` witness in Table 1 ($v = 9/50 = \frac{1}{2}(9/25)$).
- Verifier (`verify_mmv_precision_bound.py`) and vector figure (`precision_bound.pdf`) are unchanged byte-for-byte from `1.0.0`.

## 1.0.0 (2026-12-19)
- Initial release proving closed-form, zero-radical rational lower bounds `g_kc(R,d,v)` and `g_edge(R,d,v)` on the distance from `sqrt(D_ir)` to the kink-contact and interior-edge boundaries, yielding one-shot certified integer precision `k_cert` for pure-integer `isqrt` bracketing.
- Includes standalone pure-`Fraction` verifier (`11/11 ALL_CHECKS_PASSED`, dual-mode byte-identical).
