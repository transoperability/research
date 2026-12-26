# Changelog

## 1.0.1 (2026-12-25)
- Fixed exact rational 3-adic unit of `c_19`: replaced truncated-representative check with exact `Fraction(3^54 * catalan(18), 2^18)` (`u_3 = u_9 = u_27 = 2`, `u_81 = 56`; previously misstated as `u_81 = 2`).
- Added explicit CLI negative controls (`--mutate {1,2,3}` and `--negative` exiting `1`, invalid arguments exiting `2`) and an explicit `B = 3^12` quadratic-shift defect check (`2 * 3^60 mod 3^61`) to the standalone verifier (`97/97` checks).
- Added explicit monic quartic Hensel system for `S`, definitions of `P_0, S_1, e_2, P_B^{direct}, P_B^{quad}`, and definitions of `k_1(m), k_2(m)`.
- Scoped the twin repunit tower in Table 2 to the bundled fast evaluator (`eval_yk_fast`), clarified `m = 45` wording and `m = 47` congruence mod `3^59`.
- Added explicit `Q_3(sigma)^2 mod 3` expansion in the Frobenius proof and listed the 25 octadecic-only mismatch indices distinguishing them from the 15-term support of `Q_3(sigma)^19 mod 3`.
- Qualified Table 1 `k = 60` zeros, added `c_22` to Figure 1 caption, scoped Gessel (2016) and Rosen (2013) (`p >= 5`), mentioned Legendre's formula, aligned `CITATION.cff` title/keywords, and cleaned PDF metadata.

## 1.0.0 (2026-12-21)
- Initial release establishing modulo `3^59` nonadecic closure, Frobenius block factorization, and block upgrade to `B = 3^13`.
