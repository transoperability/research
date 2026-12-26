# Changelog

## 1.0.0
- Established the convex-to-concave transition of $L(s) = \ln\gamma_{\mathrm{over}}(s^2)$ in $s = \sqrt{m_0}$, with unique inflection point $s_{\min} \approx 8.414283$ ($m_{\min} \approx 70.800161$).
- Proved global unimodality of $\gamma_{\mathrm{over}}(m_0)$ and uniqueness of the crossing $m_{\mathrm{cross}} \approx 34.324851$ ($s_{\mathrm{cross}} \approx 5.858741$) under the single-sign-change property of $L''(s)$.
- Verified asymptotic derivative coefficients $L''(s) = -2 s^{-3} + s^{-4} - 14 s^{-5} - (163/9) s^{-6} + O(s^{-7})$ matching 60-digit evaluations to four significant digits at $s = 50$.
- Added pure-rational verifier (`verify_unimodality_convexity.py`) and Figure 1 generator (`raw/make_fig1.py`).
