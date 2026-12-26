# Changelog

## 1.0.4 — 2026-12-24
Previous version: 10.5281/zenodo.25546749 (1.0.3). Concept DOI: 10.5281/zenodo.24748766.

Applied corrections identified in post-release review:
- Section 1 (CRITICAL attribution fix): separated the asymptotic lower bound $G_n \ge \sqrt{2/\pi}\,n^{3/2}(1-o(1))$ (Brown and Spencer, 1971) from the asymptotic upper bound $G_n \le n^{3/2}(1+o(1))$ (Pellegrino and Raposo, 2022, arXiv:2006.12892v6, §5) in both the opening paragraph and the second paragraph.
- DOI lineage (`paper/main.tex`, `README.md`, `RUN_RECORD.md`, `CITATION.cff`, Appendix A): replaced mislabelled v1.0.1 DOI `10.5281/zenodo.24983237` with Concept DOI `10.5281/zenodo.24748766` and Previous version `10.5281/zenodo.25546749` (1.0.3); added `https://www.transoperability.org/` alongside `.com/`.
- Section 1 (before Notation): specified convergence mode ($V/n \to \sigma(t)^2 > 0$ in probability over $x$).
- Section 2 (last paragraph): clarified crossover with unrounded error constant $49.67779\ldots/\sqrt n$ ($n \ge 8668^2$) vs. rounded-up $49.68/\sqrt n$ ($n \ge 8669^2$).
- Section 3 (covariance bound): justified the $12/(t\sqrt n)$ mean-product difference via marginal coupling ($s_j \stackrel{d}{=} S_n/\sqrt n$, $d_{W_1} \le 3/\sqrt n$).
- Section 4 (Proposition 3 proof): noted $\mu(t) > 0$ explicitly to close the $m = \pm m_t$ equality classification.
- Section 5 and Appendix A: clarified one uniformly random board of order $256$ (SE $0.003$), explicitly labelled $0.85007582$ as the hard-rounding (sign) Hadamard one-step limit $\psi(\sqrt{2/\pi}, \sqrt{1-2/\pi})$, and noted `raw/observe_soft_rounding.py` depends on `numpy` and `scipy` in `README.md`.
- Verification: promoted the 12-digit certified lower bounds ($\psi(\mu(63/50),\sigma(63/50)) > 0.803615819504$, $\psi(\mu(6309/5000),\sigma(6309/5000)) > 0.803615852681$) to explicit checks in `verify_berlekamp_finite_asymptotic_v2.py` (`checks=17 fails=0`), renamed `mu_*` to `sig2_*` in `main()`, and rejected unknown CLI arguments with exit code `2` in both verifiers.

## 1.0.3 — 2026-12-22
Previous version: 10.5281/zenodo.25525325 (1.0.2).

Applied corrections identified in post-release review:
- Section 1 (paragraph before Notation): clarified that hard rounding leaves zero residual column variance so the Brown--Spencer estimate certifies only $\psi(\sqrt{2/\pi},0)=\sqrt{2/\pi}$ (although particular boards can do much better), and stated the weak-correlation hypothesis explicitly for $V/n\to\sigma(t)^2>0$.
- Section 2 (discussion after Table 1): corrected the small-$s$ fold-gain asymptotic from $\frac{2s^2}{a}\phi(a/s)$ to $\frac{2s^3}{a^2}\phi(a/s)$.
- Section 3 (Table 2, Rational upper bound column): rounded rows 3 and 4 outward (upward) from truncated $4.9908$ and $32.6869$ to valid upper bounds $4.9909$ and $32.6870$ (total row unchanged: $49.6778 < 49.68 < 50$).
- Verification (`verification/verify_berlekamp_finite_asymptotic_v2.py`): added `frac_str_up` (ceiling decimal formatting) for printed upper bounds `c_hi`, `err3_hi`, and `err4_hi`.
- Appendix A: updated the description of `verify_berlekamp_lb_20261202.py` (read-only JSON count check, order-9 symmetry boards, and Hadamard one-step limit $0.85007582$) and the Lean 4 `#print axioms` note (standard axioms `propext`, `Classical.choice`, `Quot.sound`, no `sorryAx`, and noting the three omitted declarations).
- Packaging: updated `CITATION.cff` (`type: article`, `version: "1.0.3"`, no `date-released`), `README.md`, and `RUN_RECORD.md`.

## 1.0.2 — 2026-12-15
- Updated the `arXiv:2006.12892` citation in Section 5 and the bibliography from v1 to v6 (*J. Funct. Anal.* 282(2) (2022), 109293, D. Pellegrino and A. Raposo Jr.).
- Clarified in Sections 1 and 2 why Brown–Spencer's hard sign rounding ($\sigma=0$) is replaced by clipped linear soft rounding ($m_t$, $\sigma(t)>0$), including the quadratic alignment loss vs. exponentially small Gaussian fold gain for small thresholds $t$.
- Separated the asymptotic lower bound (Theorem 1(a), $t=6309/5000$) from the explicit finite-order bound (Theorem 1(b), $t=63/50$, $n\ge 4000$) and added Table 2 itemizing the four $O(n^{-1/2})$ finite-order error terms ($C < 49.67782 < 49.68 < 50$) and the exact $n \ge 8725^2 = 76{,}125{,}625$ crossover.
- Added pure-rational companion verifier `verification/verify_berlekamp_finite_asymptotic_v2.py` (`15/15` checks in both `-I -B` and `-I -B -O` modes) and standardized control-case labels in `witnesses/berlekamp_lb_certificates.json`.
- Inlined the five pure-stdlib interval helper functions into `verification/verify_berlekamp_finite_asymptotic_v2.py` so every verifier uses only standard-library imports with no sibling import or `sys.path` mutation.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-02
- First public release.
