# Changelog

## 1.0.1 (21 December 2026)
- Qualified Theorem 1 (eq. 8) and the Abstract following post-release review: `gamma_max(d,v;M)` is the exact upper-skewness wall when `(d,v)` lies in the `(d,v)`-image of `B_M^{max}` (i.e., `a_max < M/2` and `a_max^2 (M + 2 a_max)/M < v < M a_max`). Noted the out-of-image example `M=1, (d,v)=(3/5,9/20)` (`a_max ≈ 0.40646`, `b ≈ 0.73687`, `theta ≈ -0.4071 < 0`).
- Corrected Figure 1(a) caption following post-release review: replaced "for `gamma > gamma_max`, no positive root exists" with "for `gamma` slightly above `gamma_max` (up to `gamma ≈ 9.109` in this example), `R` has no positive root", and noted the exact rational sign changes at `gamma = 10` (`R(0) = -28/5 < 0`, `R(1/2) = 93/80 > 0`, `R(1) = -29/8 < 0`).
- Softened "solve the inverse problem completely" in the Introduction; fixed Page 1 Zenodo DOI / Abstract spacing; updated `CITATION.cff` (`version: "1.0.1"`), `README.md` (updated PDF filename and `SHA256SUMS`), and `RUN_RECORD.txt`. All identities (13), `Q_max`, `Delta_max > 0`, unique positive root, and `verify_kurt_fold_inv.py` results are unchanged.

## 1.0.0 (21 December 2026)
- Initial release establishing the exact closed-form quadratic equation $Q_{\max}(a;d,v,M)=0$ and explicit upper-skewness wall $\gamma_{\max}(d,v;M)$ (Theorem 1).
- Derived the exact cubic inversion polynomial $R(a;d,v,\gamma,M)=0$ and proved the fold-bifurcation factorizations of both $R$ and $\partial_a R$ at $\gamma=\gamma_{\max}(a,v,M)$ (Theorem 2).
- Added radical-free branch selection corollary (Corollary 1), Figure 1 fold-bifurcation plot, and pure-`fractions` dual-mode verifier `verify_kurt_fold_inv.py`.
