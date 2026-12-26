# Changelog

## 1.0.0 (2026-12-19)
- Lifted exact 3-adic perturbation law to mod 59049 (3^10), capturing the first nonzero S_9 contribution (T_9 == 19683) and the first nonzero cubic perturbation term (+19683 * 2^(-1) * Q_3^3 * gamma^(-5)).
- Proved unconditional identical cancellation of the cubic term on the entire excess-5 progression m = 729q'+122, k = 3m+1 via Frobenius and triple-block cancellation of b_q mod 3.
- Verified uniform v_3 >= 10 jump (y_{3m+1} == 0 mod 59049) across all 12 triply-vanishing blocks q' = 27s+19 (0 <= s < 12).
- Added standalone fast Granville-Lucas verifier (29/29 checks, 0.106 s, 3/3 negative mutations exit 1).
