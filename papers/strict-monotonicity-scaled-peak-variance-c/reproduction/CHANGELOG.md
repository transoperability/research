# Changelog

## Version 1.0.1 (21 December 2026)

- Post-release review repairs to Section 1 (Theorem 1 proof and Remark 4): replaced the [2,4] discrete-chain and single-sample argument with the uniform analytic bound theta_m^* <= 1/2 for all real m >= 2 via phi(m) = F(m, 1/2), proving m - (m+1)theta - m theta^2 >= (m-2)/4 >= 0 and strict positivity of the bracket in (3) everywhere on [2, infinity).
- Post-release review repairs to Section 2 (Theorem 3 proof): replaced the continuity argument with the exact monotonicity of H(m) := (m+1)(1+m/t)(1-1/t)^m (t = sqrt(m+1)) on [8, infinity), proving a unique crossing m_0 in (15, 16), d_1(m) > 1 for all m >= 16, convergence to 1 from above, d_1(35) > 1.017, integer maximum at m = 36 (tail bound 59/58 for n >= 58 plus exact brackets for n = 2..57), and odd maximum at m = 35.
- Post-release review repairs to Section 4 (Open Questions 1 and 2): corrected the monotonicity threshold of d_alpha(m) to alpha^* = 0 (strictly increasing for -2 <= alpha <= 0, non-monotone for every alpha > 0), and restored the missing e^{-1/2} factor in 1 - c(m) ~ e^{-1/2}(1 + sqrt(m))e^{-sqrt(m)} together with the Lambert-W scaling sqrt(m^*(p)) ~ -1 - W_{-1}(-(1-p)/sqrt(e)) and next correction exp(-1/(3*sqrt(m))).
- Minor clarifications: described the root of F_theta = 0 as the unique zero of F_theta (interior minimum of F), updated Table 1 caption to note even m = 2 is boldface, and distinguished the integer maximum (m = 36) from the real maximizer (m approx. 35.789) in Figure 1.
- Expanded verify_scaled_peak_monotonicity.py with exact rational checks for theta_n^* < 1/2 (n = 3..57), m = 16 crossing, d_1(16) < d_1(17), (1+1/a)c(a+1) < 0.966 (a = 2..7), d_1(35) > 1.017, d_1(36) > 59/58, integer peak at 36, and odd peak at 35.

## Version 1.0.0 (21 December 2026)

- Proved global strict monotonicity of the scaled peak variance c(m) = m*(theta_m^*)^2 for all real m >= 2 using implicit differentiation and exact cancellation of 2u*theta^2 in theta^2*F_theta - 2u*F_m, with exact anchor c(2) = 1/2 and limit 1 (Theorem 1).
- Derived the universal unique-crossover law for every level p in (1/2, 1): theta_m^* crosses sqrt(p/m) at a unique parameter m^*(p) in (2, infinity) (Corollary 2).
- Refuted global monotonicity of d_1(m) = (m+1)*(theta_m^*)^2, proving it crosses 1 in (15, 16), peaks near m = 36 (approx. 1.01729), and descends back toward 1, with exact rational witnesses d_1(15) < 1 < d_1(17) and d_1(35) > d_1(51) (Theorem 3).
- Added exact rational verification script verify_scaled_peak_monotonicity.py (pure Python standard library, zero floating-point arithmetic) and 300 DPI Figure 1 generator raw/make_fig1.py.
