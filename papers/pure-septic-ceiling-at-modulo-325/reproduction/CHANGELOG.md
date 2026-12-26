# Changelog

## 1.0.0 — 2026-12-20
- Initial release completing the three-level pure-septic window `3^23–3^25` at
  modulo `3^25 = 847,288,609,443` (delta modulus `3^22 = 31,381,059,609`).
- Resolved the `T_23/T_24` split: `T_23 = 2 * 3^23`, `T_24 = 5 * 3^23`.
- Septic multiplier lifted to `c_7 = 26 * 3^19 (mod 3^22)`; `0` mismatches for
  `0 <= k < 120` (ablation yields `99` mismatches, first at `k = 14`).
- Mod-27 splitting of `t_7(3m+1)` certified (`30/40` nonzero mod 27).
- Twin repunit tower extended through `m = 13` (`m = 11` splits, `m = 12` re-converges at `2 * 3^24`).
