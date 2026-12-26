# Changelog

## 1.0.0 — 2026-12-20
- Initial release lifting the exact 3-adic perturbation theory of
  `y(sigma) = (1 + sigma/2 + 54 Q(sigma))^{1/2}` from modulo `3^23` to modulo
  `3^24 = 282,429,536,481` (pure-septic window level 2).
- Dual activation certified: `T_23 = T_24 = 2 * 3^23` (`q_23 = q_24 = 3^20`).
- Septic multiplier lifted to `c_7 = 8 * 3^19 (mod 3^21)`; `0` mismatches for
  `0 <= k < 120` (ablation yields `79` mismatches, first at `k = 14`).
- Mod-9 splitting of `t_7(3m+1)` established (`21/40` nonzero mod 9, first at `k = 16`).
- Twin repunit tower extended through `m = 12` (`m = 10` splits, `m = 11` re-converges at `3^23`).
