# Changelog

## 1.0.2 — 22 December 2026
- Post-release review: updated the Abstract and Introduction to state explicitly that the closed-form formula $\gamma_{\max}^{\mathrm{3pt}}(M,d,v)$ holds when both $a_* < M/2$ and the weight-positivity condition $p_1 = \frac{d}{2a_*} \in \bigl(\frac{M+2a_*}{2(M+a_*)},\,\frac{M}{M+a_*}\bigr)$ hold.
- Added the explicit outside-window counterexample $(M,d,v)=(1,\frac{1}{2},\frac{9}{20})$ (where $a_*=\sqrt{1/30}<1/2$ and $v>1/8$ yet $p_1=\sqrt{15/8}>1$) together with its exact boundary dual certificate $\phi(t)=\frac{49}{50}t+\frac{81}{50}|t|-\frac{8}{5}t^2$ attaining $\frac{9}{100}$ on $\{-\frac{4}{5},0,1\}$, and verified it in `verify_skew_ceiling.py`.
- Updated Figure 1(b) legend to label the blue region `$a_* < M/2$`, added the counterexample marker $(0.5,0.45)$, and expanded Figure 1(a) vertical limit to `1.82` so the left endpoint $\phi(-1)+1=1.7444$ is unclipped.
- Made the support condition $a_*<M/2$ explicit in Theorem 2's weight-positivity statement, standardized the four-part Open Questions section, updated the page 1 house block (`transoperability.org`, `lmodern`/`T1`, `pdfkeywords` without bare acronym), and fixed `README.md` to reference `SHA256SUMS`.

## 1.0.1 — 22 December 2026
- Post-release review: corrected Theorem 2 and its proof to state the exact domain where the transition line $v = \frac{9}{4}Md - M^2$ meets the feasible region $d^2 < v < Md$: precisely $d_{\mathrm{crit}} < d < \frac{4}{5}M$ (with $d_{\mathrm{crit}} = \frac{9-\sqrt{17}}{8}M$).
- Added exact upper-boundary domain checks ($d = \frac{79}{100}, \frac{4}{5}, \frac{9}{10}$) to `verify_skew_ceiling.py`.

## 1.0.0 — 20 December 2026
- Initial release establishing the exact piecewise-quadratic dual equivalence between the singularity parabola $D(M,a,x)=0$ and the three-point maximum-skewness ceiling on bounded four-moment domains.
