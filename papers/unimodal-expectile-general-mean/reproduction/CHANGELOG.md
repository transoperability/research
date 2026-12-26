# Changelog

## 1.0.3 (22 December 2026)

Revisions addressing four post-release review items on Version 1.0.2 (`doi:10.5281/zenodo.25510807`):

1. **Theorem 1 preamble (`x_*` membership):** Replaced the unqualified claim `$x_* \in (m_0, 1)$` with the exact closed form `$x_* = 1 - \frac{2(1-a_1)(1-m_0)}{3-a_1-2m_0} \in (a_1, 1)$` and the exact condition `$x_* > m_0 \iff m_0 < (1+a_1)/2$`, noting that when `$x_* \le \max(m_0, \mu)$` the tail branch covers all of `$(\max(m_0, \mu), 1)$`.
2. **Theorem 1, item 2 (boundary branch and proof):** Relaxed `$(\alpha, \gamma > 0)$` to `$(\alpha \ge 0, \gamma > 0)$` and added the complete `$T(a)$` sign proof showing `$b_0 > x$`, `$\alpha \ge 0$`, and `$\gamma > 0$`.
3. **Section 2 (supporting quadratics before Theorem 1):** Replaced the false claim that convexity of `$\psi_x$` forces every supporting quadratic majorant to be convex with the accurate statement that each extremal value is certified by an explicit convex quadratic majorant (noting that a concave quadratic majorant can touch `$\psi_x$` only at `$\{0,1\}$`).
4. **Abstract (scope and cleanup):** Scoped the opening sentence explicitly to `$\tau \in (1/2, 1)$` for `$E_{\max}$` and `$\tau \in (0, 1/2)$` for `$E_{\min}$`, non-degenerate `$v_T > 0$`, all above-mode branches (after reflection where applicable), and the interior below-mode regime. Removed the duplicated phrase `"no concave-majorant branch occurs."`.
5. **House block and metadata:** Updated Page 1 author block (`https://www.transoperability.com/` and `https://www.transoperability.org/`, full ORCID URL, `Previous public version DOI: doi:10.5281/zenodo.25510807`), removed bare `ToT` from PDF keywords, adopted the 4-part `Open questions` structure (`Settled.`, `Open.`, `Decisive step.`, `Start here.`), and kept `verification/verify_release.py` byte-identical to Version 1.0.2.

## 1.0.2 (22 December 2026)

- Prior public version (`doi:10.5281/zenodo.25510807`).
