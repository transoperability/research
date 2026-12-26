# Changelog

## 1.0.1 — 2026-12-24
- Post-release review repairs:
  - Corrected definition of `G` from `1 - W^2 u^2` to `G = (1 + W^2 u^2)^{1/2} = cosh(Y - eta)` (with `G = 5/4` at `W = 3/4, u = 1` in Remark 1 and Table 1).
  - Printed the explicit all-order closed forms `R_even`, `R_odd`, and `tau^2 I_0` and added a proof sketch to Theorem 1.
  - Corrected "identically nonzero" to "not identically zero" with the isolated-zero note (`W ≈ -4.4012` at `u = 1, s = +1`) and restricted `c_0 > 0`.
  - Corrected the integer-mode solution forms `b_+(x) = x^{-m} P_m(x)` and `b_-(x) = e^{-x} x^{-m} Q_{m-1}(x)` and added the closed-form Abel constant `C_m = (-1)^{m-1} m^{-1} (m!/(2m-1)!)^2` in Proposition 2.
  - Separated the two Kord/Haddadi Moghaddam bibliography entries (`arXiv:1911.05455`, `arXiv:2002.09752`) and removed the unverified `(A,H)` formulation attribution.
  - Defined `q`, `alpha`, and the formal `kappa = 1` limit; aligned Page 1 metadata (`https://www.transoperability.org/`, Concept DOI `10.5281/zenodo.25580241`).

## 1.0.0 — 2026-12-24
- Initial release addressing the stiff-EoS kappa = 1 case omitted by Proposition 1 of Haddadi Moghaddam (arXiv:2612.28546v2, v2 equation numbering).
- Derives all-order tau*I_1 = R_even + R_odd/G^3, resolves kappa = 1 via I_0 obstruction on c0*exp(A*e^{+-eta}), documents Abel constants C_m (m<=12), a=1 Cauchy-Euler remark, and acoustic threshold q_crit^2 = (1-kappa)^2/(4*kappa).
- Adds independent C replay (`verification/replay_resistive_bjorken.c`).
