# Changelog

## [1.0.1] - 2027-01-01
- Post-release review repair: replaced the equality sign in Eq. (3) with an asymptotic expansion sign (`\sim \sum_{k=2}^{\infty} c_k s^{-k}`).
- Updated Corollary 1 to state the term-by-term differentiation of the asymptotic expansion $L'(s) \sim \sum_{k\ge 2} (-c_k) s^{-k}$ and added the proof separating $C(1/s)$ from the exponentially small remainder $\varepsilon'(s)$ via $R=1-c=e^{\Phi(c,s)}$.
- Recompiled PDF (`convex-concave-criterion-25479168-1.0.1.pdf`) and refreshed `RUN_RECORD.txt` and `SHA256SUMS`.

## 1.0.1 (2027-01-01)
- Revised the title, abstract, Section 2, Section 3, Section 5, and Figure 1 caption to frame Theorem 1 explicitly as a conditional criterion: global uniqueness of $s_{\mathrm{cross}}$ and $s_{\min}$ follows if $L''(s)$ changes sign once from positive to negative, while the single sign change itself is supported numerically on $[\sqrt{2}, 22]$ and asymptotically in the tail rather than rigorously enclosed on the full domain.
- Added the missing hypothesis $\lim_{s\to\infty} L(s) = 0$ to Theorem 1(i) so that the limit $\gamma_{\mathrm{over}}(m_0) \to 1^-$ in Theorem 1(c) follows directly.
- Added the exact $m=2$ left-endpoint derivation ($\theta_*'(2)=\ln 2-3/4$, $c'(2)=2\ln 2-5/4$, $\theta_*''(2)=-15\ln^2 2+18\ln 2-21/4$, $c''(2)=-26\ln^2 2+32\ln 2-39/4$, and $L'(\sqrt{2})<0$ via $0.6931 < \ln 2 < 0.6932$) in Section 3 and as an exact symbolic check in `verify_unimodality_convexity.py`.
- Corrected the four-term truncated asymptotic table entries at $s=15$ ($-1.999911 \to -2.000922$), $s=20$ ($-1.987826 \to -1.987264$), and $s=30$ ($-1.982891 \to -1.982893$).
- Aligned the abstract precision statement at $s=50$ with the text ("five significant digits").
- Added convergence justification for term-by-term differentiation in Corollary 1 and noted the unquantified $O(s^{-7})$ remainder.
- Updated Table 1 row labels $5.86^{*}$ ($s_{\mathrm{cross}}$) and $8.41^{\dagger}$ ($s_{\min}$) and updated the `README.md` reference from `SHA256SUMS.txt` to `SHA256SUMS`.
- Updated `verify_unimodality_convexity.py` with bisection bracket checks, explicit 20-term atanh tail bound ($<7\times 10^{-26}$), node margin check ($|L'(6)|>0.0014$), exact 6-decimal asymptotic table check, second negative control (`--negative-sign`), and strict CLI argument rejection (exit 2). Documented in Section 4 that the secant check witnesses existence (not uniqueness) of convex and concave points.

## 1.0.0
- Numerically located the convex-to-concave transition of $L(s) = \ln\gamma_{\mathrm{over}}(s^2)$ in $s = \sqrt{m_0}$, with observed inflection point $s_{\min} \approx 8.414283$ ($m_{\min} \approx 70.800161$).
- Proved a conditional criterion for global unimodality of $\gamma_{\mathrm{over}}(m_0)$ and uniqueness of the crossing $m_{\mathrm{cross}} \approx 34.324851$ ($s_{\mathrm{cross}} \approx 5.858741$) under the single-sign-change property of $L''(s)$.
- Checked asymptotic derivative coefficients $L''(s) = -2 s^{-3} + s^{-4} - 14 s^{-5} - (163/9) s^{-6} + O(s^{-7})$ matching 60-digit evaluations to five significant digits at $s = 50$.
- Added rational verifier (`verify_unimodality_convexity.py`) and Figure 1 generator (`raw/make_fig1.py`).
