# Changelog

## Version 1.0.0

- Proved the universal $-1/m_0$ asymptotic gap law for any $C^3$ curve with stretched-exponential defect $1 - c(m) = K\sqrt{m}\,e^{-\sqrt{m}}(1 + a_1 m^{-1/2} + O(m^{-1}))$, showing exact cancellation of the subleading coefficient $a_1$ in $\Delta\gamma(m_0) = \gamma_{\mathrm{mono}}(m_0) - \gamma_{\mathrm{over}}(m_0)$.
- Located the sign reversal at $m_{\mathrm{cross}} \approx 34.324851$ ($\gamma_{\mathrm{over}} = \gamma_{\mathrm{mono}} \approx 0.877242$) and the global negative trough $\Delta\gamma_{\min} \approx -0.009751$ near $m_0 \approx 70.75$ using 60-digit analytic derivatives.
- Added exact rational verifier `verify_gap_sign_reversal.py` (pure `fractions.Fraction` and `sys`, dual-mode deterministic, `--negative` self-test).
- Added two-panel Figure 1 (`raw/fig1_gap_sign_reversal.png`) illustrating the sign reversal and convergence to $-1$.
