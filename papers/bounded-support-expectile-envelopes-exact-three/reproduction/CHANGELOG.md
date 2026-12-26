# Changelog

## Version 1.0.2 (23 December 2026)

Revision following post-release review of v1.0.1 (`doi:10.5281/zenodo.25316099`) and v1.0.0 (`doi:10.5281/zenodo.25303274`):

- **Abstract:** Qualified the scope to the sharp upper expectile envelope $E_{\max}(\tau;\mu,\sigma^2)$ for $\tau\in(1/2,1)$ and, by reflection, the sharp lower envelope $E_{\min}(\tau;\mu,\sigma^2)$ for $\tau\in(0,1/2)$.
- **Section 1:** Replaced the phrase "piecewise-linear stop-loss envelopes" with the accurate description: the payoff kernels $(t-x)_+$ are piecewise linear, while the stop-loss envelope is affine in the two boundary regimes and a hyperbola arc in the interior regime. Qualified coherence as holding for $\tau\ge 1/2$.
- **Theorem 1 attribution:** Added explicit attribution to the classical actuarial bounded-range mean-variance stop-loss bounds of De Vylder and Goovaerts (1982) and Jansen, Haezendonck, and Goovaerts (1986), and added both entries to the bibliography.
- **Open Questions & Acknowledgements:** Structured Open Questions into Settled / Open / Decisive step / Start here, separated Acknowledgements from the verbatim Use of AI tools statement, and confirmed Table 1 lists $\{\tfrac{51}{160},1\}$.
- **Verification:** Re-ran `verification/verify_release.py` under strict flags (`-I -S -B -W error` and `-I -S -B -O -W error`) with byte-identical output.
