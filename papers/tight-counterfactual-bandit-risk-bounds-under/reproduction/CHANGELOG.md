# Changelog

## Version 1.0.2

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25855103`), this revision applies targeted precision fixes:

- **Key idea worked example (p. 1):** Corrected the $K = 3$ assumption-free Makarov threshold at $\alpha = 0.01$ from `0.995` (equal Bonferroni split) to `0.99` (Makarov), matching the paper's formula and verifier baseline.
- **Theorem 2.1(c) (Staircase grid copula domain):** Explicitly stated the hypotheses `F_{a,x}(s_0) = 0` and `z = +infinity` (`u_0 = 0`, `u_L = 1`, with tied steps merged first) for the `[0, 1]^2` extension `C^*(u_i, 1) := u_i`, noting that for finite `z` (`u_L < 1`) the identity is claimed only on the grid `{u_i} x {v_j}`.
- **Abstract & Theorem 2.1(a):** Clarified limit attainment (`nu' -> nu+`) for the 4-block copula and circle-arc coupling, and stated explicitly that the `O(m^2)` discrete DP requires a zero-tail anchor `s_0` on the grid (enforced by the verifier).
- **Theorem 3.1(a), Theorem 4.1(c) & Table 1:** Separated threshold `theta_j` from risk allocation `a_j` in Theorem 3.1(a), noted that design-only blow-up elimination is conditional on realized calibration covariates unless an a-priori bound on `q_a` gives a design-stage lower bound on `N_{eff,a}(x)`, and aligned Table 1 rounding (`0.5882`, `0.2941`) with the text.
- **Bibliography & metadata:** Added verified Crossref DOIs to all eight classical references, scoped the prior-art statement to the cited works and public archives checked, and added v1.0.1 DOI `10.5281/zenodo.25855103` to `CITATION.cff`.

## Version 1.0.1

Added the zero-tail starting constraint and Lehmann (1966) lower-set PQD proof to Theorem 2.1(a), the `K >= 3` circle-arc coupling proof and exact integer checks to Theorem 2.1(b), the grid sub-copula proof to Theorem 2.1(c), retracted un-packaged numerical LP/Beta claims, cited Ruschendorf (1982) and Vovk and Wang (2020) in Theorem 3.1(b), and clarified Section 4 positivity, lower quantile, and design-only measurability.
