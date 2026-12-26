# Changelog

## 1.0.1 — 2026-12-20
- Replaced the erroneous valuation formula `v_3(c_m) = 3m - 3 - v_3(m!)` in Section 1 after eq. (1) with the exact Catalan formula: `C_j = binom(2j,j)/(j+1)`, `c_m = (-1)^(m-1) 3^(3m-3) C_(m-1)/2^(m-1)`, `v_3(c_m) = 3m - 3 + v_3(C_(m-1)) >= 3m - 3`, proving all `m >= 11` vanish modulo `3^29` (and `3^30`).
- Corrected the printed modulus of `q_k` in the Abstract from `3^{k-3}` to `3^{29}` (independent of `k` at precision `3^{32}` after exact division of `T_k` by `27`).
- No numerical outputs, tables, figures, or verifier code changed (`64/64 PASS`, 0-byte `-O` diff).

## 1.0.0 — 2026-12-20
- Advanced exact decic-order 3-adic certification from modulus `3^31` to `3^32 = 1,853,020,188,851,841`.
- Verified `0/120` decic-law mismatches on `0 <= k < 120` and documented the `60` nonic-only ablation mismatches (`24/8/28`), showing that the previously empty class `k ≡ 1 (mod 3)` fills exclusively at `v_3(t_10) = 1`.
- Computed the 17-term sparse polynomial `Q_9^10 mod 9` (`max_shift = 41`).
- Certified the `B = 3^10` Wolstenholme quadratic shift modulo `3^32` (`BS_1 ≡ B^2 e_2 ≡ 343,151,886,824,415`) and cross-checked `P_B(B)` modulo `3^34`.
- Extended the base block `m = 122` and twin repunit tower `m = 16..20` modulo `3^32`, establishing re-convergence at `m = 19` (`y_1 = y_2 = 3^31`).
- Added deterministic pure-stdlib dual-mode verifier (`64/64 PASS`, 0-byte `-O` diff, `3/3` single-mutation tests `rc=1`).

## Version 1.0.2 (2026-12-21)
- Table 2: Clarified precision of unit residues $u = y/3^{m+12} \bmod 3^{\min(3,20-m)}$ (mod 27 for $m=16,17$, mod 9 for $m=18$, mod 3 for $m=19$, and undetermined `---` at $m=20$).
- Figure 1(b) and caption: Updated y-axis label, x-tick precision labels, callout annotation, and caption so residues at $m=18,19$ are not mislabelled as mod 27.
- Abstract: Written $y_1 \equiv y_2 \equiv 3^{31} \pmod{3^{32}}$ as a congruence.
- Unchanged: All ten Table 2 residues mod $3^{32}$, Theorem 1, Proposition 2, Table 1, and `verify_mod1853020188851841_decic.py` (byte-identical to v1.0.1).
