# Changelog

## Version 1.0.1 (21 December 2026)

- Post-release review fix: corrected the asymptotic leading constant for the peak deficit `1/sqrt(m) - theta_k^*` from `1/2` to `1/(2 sqrt(e))` in the Abstract, Theorem 2 display (3), Figure 1(a) caption, and Version 1.0.0 changelog entry.
- Post-release review fix: replaced the "Exponential convergence" paragraph in the proof of Theorem 2 with a complete derivation of both the factor-`1/2` finite-`m` upper bound in (3) (using `s = sqrt(m) theta_k^* > sqrt(3/5)` and `e^{-3/10}/(1+sqrt(3/5)) < 0.418 < 1/2`) and the exact asymptotic `1/(2 sqrt(e)) (1 + o(1)) exp(-sqrt(m))` (retaining the `e^{-1/2}` factor from `(1 - theta_k^*)^m`).

## Version 1.0.0 (21 December 2026)

- Proved strict concavity of the rho-independent Phase-I universal even-moment gap shape Phi_m(x) (m = 2k - 1 >= 3) and derived its exact critical polynomial f_m(theta) = m*theta^2 + (1 - theta)^m*(1 + m*theta) - 1 (Lemma 1).
- Established the universal peak-location bracket 1/sqrt(m+2) < theta_k^* < 1/sqrt(m) for all k >= 2, the sharpened bound 1/sqrt(m+1) < theta_k^* < 1/sqrt(m) for all k >= 9, and the exponentially fast convergence 1/sqrt(m) - theta_k^* = (1/(2 sqrt(e)))(1 + o(1)) exp(-sqrt(m)) (Theorem 2).
- Proved the exponentially tight peak-value sandwich (sqrt(m) - 1)^2 < G_{2k}(theta_k^*) < (sqrt(m) - 1)^2 + sqrt(m+2) exp(-(m+1)/sqrt(m+2)) and the critical asymmetry order threshold k_0(rho) = ceil((1 + (1 - rho)^{-2})/2) (Corollary 3).
- Added exact rational verification script verify_universal_gap_peak_scaling.py (pure Python standard library, zero floating-point arithmetic) and 300 DPI Figure 1 generator raw/make_fig1.py.
