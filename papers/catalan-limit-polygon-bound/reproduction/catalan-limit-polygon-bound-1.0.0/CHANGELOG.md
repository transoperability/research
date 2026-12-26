# Changelog

## 1.0.0 (2026-12-26)

- Initial release presenting the Catalan-constant limit `(1/4) exp(8G / pi)` of the normalized Tang–Wang regular-polygon lower bound (arXiv:2612.38194v1, Proposition 5.4), uniqueness of the global maximizer `alpha* = 1/4`, and certified finite witnesses `F_{13,2} > 2.2277` and `F_{109,18} > 2.513`.
- Explicitly states that the supremum over all finite pairs `(q, r)` is not proved here (checked numerically for all 3,994,002 pairs with `p <= 4000`, all below the limit).
- Credits the rank `<= 2` bound `R_beta(P) <= 2` and Gumbel random-cut lemma to S. Vaseghi (doi:10.5281/zenodo.24346395, Lemma 2.1 and Theorem 2.2) and presents Proposition 2 as a short self-contained re-proof.
- States cut-cone LP duality over `t in R` with the counterexample `P = eJ + (1 - e)I` showing necessity of negative `t`.
- Cites Baldi–Kummer (arXiv:2609.03934v1) and Zhou (doi:10.5281/zenodo.22030975) for the rank-3 failure threshold (with `Theta^5` approached, not attained).
- Cites `mihai14feb/lorentzian-ratios-no-universal-bound` (Lean 4 with Mathlib, not peer reviewed) for the negative answer to footnote 3 of arXiv:2510.25030v3, restricting the open question to fixed rank `r >= 3`.
- Uses printed theorem/proposition/conjecture numbers from arXiv:2510.25030v3 and arXiv:2612.38194v1.
- Documents exact scope of the Lean 4 file (integer identities, finite Bernoulli identity, sign lemma, and arithmetic from decimal bracket inputs).
- Renames the internal 64-bit output digest helper identifier in the Python and C99 verifiers to `digest_64` / `OUTPUT_DIGEST_64` while preserving the exact algorithm and digest value `d3d1d467c42a7f78`.
- Prefixed entries in root `SHA256SUMS` with `catalan-limit-polygon-bound-1.0.0/` so `sha256sum -c SHA256SUMS` resolves directly from the extracted archive root.
