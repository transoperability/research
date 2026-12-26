# Changelog

## Version 1.0.0 (2026-12-24)
- Initial release of the short research note proving optimality of the $\theta + 1/2$ exponent for $\kappa$-balanced planted-null rank-one quadratic reductions ($\theta = \log_d k > 1/2$) against the tracking-OCO construction of Assos, Brahmbhatt, and Hazan (`arXiv:2610.20416v1`).
- Framed the independent-label identity as a Remark and the coherent-label construction ($M = d = r^2$) as an explicit Example.
- Documented exact verification scopes for the independent checker (19/19, 5 mutations rejected), scalar/diagonal verifiers (60/60), Lean 4 scalar identities, and analytic Hanson–Wright proof.

## Version 1.0.1 (2026-12-24)
- Applied all post-release review fixes for v1.0.0 (`10.5281/zenodo.25596745`, Concept DOI `10.5281/zenodo.25596744`):
  - Explicitly stated the active-block condition $k_{\mathrm{act}} \le k$ in the Abstract, Corollary, and Open questions, and replaced $\omega(\cdot\operatorname{polylog}(d))$ with the exact diverging threshold ratio.
  - Corrected Example and worked-example normalization to $H = M I_d$ ($c_1 = c_2 = 1$).
  - Corrected Remark Gram matrix definition to $P = A A^\top / n$ ($n \times n$).
  - Clarified Theorem 2 runtime (polynomial in $d$, $K$, $T = \sum_b |B_b|$, given $H, c_1, c_2, \delta$, with $O(d^3)$ for $H^{-1/2}$) and deterministic acceptance event.
  - Added the $p > s$ condition and $\beta$ lower-bound note for Lemma A.1, phrasing optimality as the combination of the barrier and the $\beta \to 1/2^-$ approach of the Assos--Brahmbhatt--Hazan construction.
  - Enforced strict CLI argument validation (exit code 2 on unknown flags/values) in both Python verification scripts.
  - Noted Hanson--Wright constant absorption, unit-ball comparator validity, $m=2$ role, and `thm15`--`thm16` limit scope in Table 1; added both `.com` and `.org` URLs on p. 1.
- Recompiled `paper/main.pdf`, re-ran verification suites, and refreshed `SHA256SUMS`.
