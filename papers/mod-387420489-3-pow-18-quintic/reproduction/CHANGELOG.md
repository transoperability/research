# Changelog

## 1.0.0 (2026-12-19)
- Lifted the odd-cycle perturbation law from precision 3^17 (129,140,163) to precision 3^18 (387,420,489), the exact ceiling of the quintic truncation.
- Verified zero new Hensel term activations at 3^18 (T_17..T_21 vanish with valuations 18, 19, 18, 19, 20) and exact q_k = ((T_k // 27) * 2^(-1)) mod 3^15.
- Extended the O(log_3 n) Wolstenholme-block unit-factorial evaluator at B = 3^9 = 19,683 to modulus 3^18 via S_1 = 2 * 3^17 (so B * S_1 == 0 mod 3^18).
- Uncovered the twin repunit escalation tower at t in {40, 121, 364} on both d_3 = 1 and d_3 = 2 branches: splitting at t = 40 (2*3^16 vs 5*3^16), re-converging at t = 121 (1*3^17, exact v_3 = 17), and vanishing mod 3^18 at t = 364 (v_3 >= 18).
- Lifted the quintic cancellation law from modulo 9 to modulo 27: t_5(27r + 7) == 0 (mod 27) for 1 <= r <= 100.
- Standalone read-only verifier: 52/52 PASS, DIFF=0, 3/3 mutations rejected with rc=1.
