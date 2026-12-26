# Changelog

## 1.0.1 (21 December 2026)
- Qualified the strict ordering statement `0 < a_cross(d,v;M) < a_max(d,v;M)` across the abstract, introduction, Section 2 heading, Theorem 2 title/statement, and Figure 1 caption following post-release review: it holds for every `(d,v)` with `M a_max > v` (in particular every fiber attained on `B_M^{max}`) and, by (10), for every fiber attained on `B_M^{cross}`, rather than unconditionally on `d in (0,M)`, `v in (d^2,Md)`. Added the explicit counterexample `(M,d,v)=(1,1/2,49/100)` (`a_max ≈ 0.08165`, `a_cross ≈ 0.21464`) and the brief proof paragraph for Corollary 1.
- Updated `README.md` (updated PDF filename and `SHA256SUMS`), `CITATION.cff` (`version: "1.0.1"`), and `RUN_RECORD.txt`. All identities (8), (10), Theorem 1, and `verify_kurt_cross_bound.py` results are unchanged.

## 1.0.0 (21 December 2026)
- Initial release characterizing the exact lower crossover surface $\mathcal{B}_M^{\mathrm{cross}}$ ($b=b_{\mathrm{cross}}(a,M)=a(M+3a)/(M-a)$, $r=M$, $\Delta_-=-16a(M+a)^2/(M-a)<0$) and deriving the exact quadratic inversion $Q_{\mathrm{cross}}(a;d,v,M)=0$ and explicit $\gamma_{\mathrm{cross}}(d,v;M)$ (Theorem 1).
- Proved the one-line difference identity $Q_{\mathrm{cross}}(a)-Q_{\max}(a)=a(Ma-v)$ and boundary ordering $0<a_{\mathrm{cross}}<a_{\max}$ (Theorem 2).
- Added the optimal root window corollary (Corollary 1), Figure 1 boundary-anatomy plot, and pure-`fractions` dual-mode verifier `verify_kurt_cross_bound.py`.
