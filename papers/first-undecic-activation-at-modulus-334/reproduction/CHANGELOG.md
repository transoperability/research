# Changelog

## 1.0.0 — 2026-12-20
- Opened the three-level pure-undecic 3-adic window (`3^34`–`3^36`) at modulus `3^34 = 16,677,181,699,666,569`.
- Certified `0/120` undecic-law mismatches on `0 <= k < 120` and documented `56` decic-only ablation mismatches with exact symmetric split `16/24/16` (earliest `k = 22`).
- Established the exact Frobenius factorization `Q_3^11 ≡ Q_3^9 * Q_3^2 (mod 3)` (15 nonzero terms, `max_shift = 44`).
- Verified persistent `B = 3^10` Wolstenholme balance `BS_1 ≡ B^2 e_2 ≡ 343,151,886,824,415 (mod 3^34)` (`d_33 = 0`) and cross-checked `P_B(B)` modulo `3^36`.
- Extended base block `m = 122` and twin repunit tower `m = 18..22` modulo `3^34`, confirming alternating re-convergence `(2, 1, 2, 1) * 3^(h-1)` at `m = 21` (`1 * 3^33`).
- Added deterministic pure-stdlib dual-mode verifier (`67/67 PASS`, 0-byte `-O` diff, `3/3` single-mutation tests `rc=1`).

- Corrected the displayed valuation formula in Section 1 to the exact Catalan identity `v_3(c_m) = 3m - 3 + v_3(C_{m-1}) >= 3m - 3` (verified for `m = 1..20` in exact rational arithmetic) and refined Open Question 2 regarding the `B = 3^n` harmonic-sum discrepancy threshold.
