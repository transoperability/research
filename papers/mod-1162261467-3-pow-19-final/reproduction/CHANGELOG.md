# Changelog

## 1.0.0 (2026-12-19)
- Lifted the odd-cycle perturbation law to precision 3^19 (1,162,261,467), the exact final pure-quintic level before the sextic term enters modulo 3^20.
- Captured simultaneous dual activation of T_17 = 1 * 3^18 and T_19 = 2 * 3^18 (both v_3 = 18) with exact q_k = ((T_k // 27) * 2^(-1)) mod 3^16.
- Enlarged Wolstenholme-block size to B = 3^10 = 59,049, restoring S_1 == 0 (mod 3^19) identically.
- Extended the twin repunit escalation tower t_m = (3^m - 1)/2 through m = 7 (k = 581,202,178): split at t_5 = 121 (7*3^17 vs 4*3^17), re-converge at t_6 = 364 (2*3^18, exact v_3 = 18), and vanish mod 3^19 at t_7 = 1,093 (v_3 >= 19).
- Lifted the quintic cancellation law from modulo 27 to modulo 81: t_5(27r + 7) == t_5(81r + 7) == 0 (mod 81) across 1 <= r <= 100.
- Standalone read-only verifier: 50/50 PASS, DIFF=0, 3/3 mutations rejected with rc=1.
