# Exact spin-orbit threshold degeneracies and depressed-cubic reduction in three-planet zeroth-order resonances

Version `1.0.0` (15 December 2026) — Henry Chan Jung (ORCID `0009-0007-6512-3326`, B2AGI · TRANSOPERABILITY).

## Scope
Assumption-change follow-up to the non-degenerate ($k_0 = 0$) spectral classification of the restricted circular three-planet zeroth-order resonance model. Dropping $k_0 = \#\{j : L_j = 3S_j\} = 0$ to allow $k_0 \in \{1, 2, 3\}$ yields the global factorization $P(\lambda) = \lambda^{k_0 - 1} Q_{6 - k_0}(\lambda)$, exact zero-root multiplicity $k_0 - 1$, $\operatorname{sgn}(Q_{6-k_0}(0)) = (-1)^{k_-}$, a complete six-regime spectral classification, and a depressed-cubic reduction $Q_3(\lambda) = \lambda^3 + \omega_{\mathrm{lib}}^2\lambda + \alpha_{\mathrm{tot}}$ at the triple threshold $k_0 = 3$.

## Structure
- `paper/main.tex`, `paper/main.pdf`: US Letter LaTeX source and compiled 4-page manuscript.
- `evidence/verify.py`: Pure-integer Python 3 verifier (zero floats, zero divisions, zero assertions, zero exception handlers, zero third-party packages) certifying all 6 threshold regimes (`pos_checks=48`, `pos_fails=0`) and rejecting 4 negative controls (`neg_rejected=4/4`).
- `evidence/witnesses.json`: Exact reduced polynomials, zero-root multiplicities, $Q_{6-k_0}(0)$ values, and Sturm sign-change brackets.

## Reproduction
```bash
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638083
