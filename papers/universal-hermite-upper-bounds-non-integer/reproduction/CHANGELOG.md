# Changelog

## 1.0.1 — 23 December 2026
Post-release review patch against version 1.0.0 (`doi:10.5281/zenodo.25521983`):
- **Corollary 1(2):** Removed "sharp" from the Chernoff tail bound statement and clarified that it is in general not attained even when the underlying MGF bound is attained.
- **Theorem 1, Abstract, Open Questions, Corollary 1(1):** Weakened the regularity hypothesis from `phi in C^3([0,T])` to `phi in C^1([0,T])` three times differentiable on `(0,T)`, proved via Rolle's theorem applied to `g(s) = phi(s) - P(s) - K(s - c)^2(s - T)`, covering all real `p > 2` in Corollary 1(1).
- **Abstract & Section 2:** Added classical Markov–Krein and Laplace-transform attributions (`Karlin & Studden 1966`, `Krein & Nudelman 1977`, `Eckberg 1977`).
- **Open Questions:** Noted that asymmetric points with `c <= S` and `p_same < 0` also lie outside the attainment regimes.
- **House block & hygiene:** Separated ORCID/version line in the page-1 header, added verbatim Acknowledgments and AI Disclosure statements, updated `CITATION.cff` (`type: article`, no `date-released`, prior DOI), and packaged inside a single top-level directory with refreshed `SHA256SUMS`.

## 1.0.0 — 22 December 2026
Initial release (`doi:10.5281/zenodo.25521983`).
