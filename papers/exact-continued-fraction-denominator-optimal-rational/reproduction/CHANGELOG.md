# Changelog

## 1.0.1 (2026-12-21)
- Post-release review fix: added the absolute value to the closed-form edge radical `s_e = |(2R-d) sqrt(R^2+6Rd+d^2) - d(R+d)|/2` in Section 1 and stated the exact sign condition `5d^2 <= R^2 + 5Rd` (`d <= ((5+3 sqrt(5))/10) R`).
- Post-release review fix: aligned Theorem 3 continued-fraction recurrences and initial values to standard indexing (`p_{-2}=0, p_{-1}=1, q_{-2}=1, q_{-1}=0`, `p_m = a_m p_{m-1} + p_{m-2}`, `q_m = a_m q_{m-1} + q_{m-2}`), matching Table 1 and `verify_mmv_cf_brackets.py`.
- Post-release review fix: tightened the Proof of Theorem 2 to handle the initial `1/0` bound via `U < 1` (`1/1 >= U` ensures `d >= 1` from step 2 on), unimodular preservation `(b+td)c - (a+tc)d = 1`, finite termination, and uniqueness of the minimal-denominator mediant.
- Hygiene: removed `date-released` from `CITATION.cff` and added `transoperability.org` to the Page 1 author block.

## 1.0.0 (2026-12-19)
- Initial release establishing exact radical-free admissibility and upper-endpoint comparison on `(A, min(s_e, S_L))`, Stern–Brocot minimum-denominator witness search (`r* = p*/q*`), and exact integer continued-fraction enclosing brackets `[l_m, u_m]` of `s = sqrt(D)`.
- Verified across 238 strict-interior rational cases (`q* < 10^k` in 238/238, max ratio `1000/3` at `MAX_RATIO`; CF `max(q_l, q_u) < 10^k` in 215/238) via `verify_mmv_cf_brackets.py`.
