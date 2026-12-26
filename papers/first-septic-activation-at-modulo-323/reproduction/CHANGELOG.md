# Changelog

## 1.0.0 (2026-12-19)
- Initial archived release establishing the exact modulo-3^23 (94,143,178,827) septic perturbation law.
- Verified exact first septic (m = 7) activation (v_3 = 22, c_7 == 2*3^19 mod 3^20) and opening of the three-level pure-septic window (3^23-3^25).
- Proved unconditionally via Frobenius factorization and Lucas's theorem that t_7(3m+1) == 0 (mod 3) for all m >= 0.
- Resolved exact m = 10 re-convergence of the twin repunit tower at y_k == 2*3^22 = 62,762,119,218 (mod 3^23) up to k = 15,690,601,249.
- Added fast window-cached read-only pure-stdlib Python verifier (59/59 PASS in 2.80 s, 3/3 mutations detected with rc=1).
