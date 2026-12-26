# Changelog

## Version 1.0.4 (24 December 2026)

- Post-release review fixes:
  - Added verified Concept DOIs (and cited version DOIs) for all six self-citations `h118`–`h123` in References, and added Concept DOI `10.5281/zenodo.25478298` and Previous public version DOI `10.5281/zenodo.25554656` on page 1.
  - Completed the proof of Corollary 2 inline: added the compactness attainment argument on `[2, M]` (showing `gamma_over(m) > 1 - delta/2` for `m > M` and `gamma_over(2) > 1 > gamma_over(M)`), cited `c'(m) > 0` on `[2, infinity)` from `h118`, and added the explicit derivation of `gamma_over(s^2) = 1 - s^-1 + (2/3)s^-2 + O(s^-3)` and `d/ds ln gamma_over(s^2) = s^-2 - (1/3)s^-3 + O(s^-4)`.
  - Defined `delta(s) := 1 - c(s^2)` explicitly in Introduction item (iii).
  - Updated Section 4 wording from "across [2, 100]" to "at seven sample points in [2, 100]" and clearly labeled the 60-digit evaluations and `[2, 800]` global minimality as numerical observations outside the exact rational verifier gate.
  - Updated Figure 1(a) annotation (`raw/make_fig1.py` and regenerated `raw/fig1_exact_gap_identity.png`) from "Global min" to "Numerical global min".
  - Added certified pure-`Fraction` check `GAMMA_OVER_2_GT_1=PASS` to `verify_exact_gap_identity.py` proving `gamma_over(2) = sqrt(2)*(16*ln(2) - 10) > 1` using a 12-term positive-term truncation of `ln(2)` and `sqrt(2) > 7/5`.

## Version 1.0.3 (23 December 2026)

- Post-release review fixes:
  - Corrected Corollary 2's asymptotic hypothesis expansion for the curve in Section 1: weakened the general hypothesis to $\gamma_{\mathrm{over}}(s^2) = 1 - s^{-1} + O(s^{-2})$ with $\frac{d}{ds}\ln\gamma_{\mathrm{over}}(s^2) = s^{-2} + O(s^{-3})$, stated the exact expansion $\gamma_{\mathrm{over}}(s^2) = 1 - s^{-1} + \tfrac{2}{3}s^{-2} + O(s^{-3})$ (replacing the erroneous $-\tfrac{1}{2}$ coefficient).
  - Updated Version 1.0.3 metadata: explicit `Previous public version DOI: doi:10.5281/zenodo.25527741`, both author URLs on page 1, `CITATION.cff` (`type: article`, version `1.0.3`).

## Version 1.0.2 (22 December 2026)

- Corrected Table 1 row `m0 = 34.3249` from `+0.000000000000` to `-0.000000046189`.
- Added `[2, infinity) subseteq I` to Corollary 2 and qualified Corollary 3 for non-strict minima.
- Added four-part Open Questions section and clarified verifier midpoint scope.

## Version 1.0.1 (22 December 2026)

- Strengthened Corollary 2 regularity, fixed Corollary 1 converse to strict local minima, added `C^3(I)` to Corollary 3.

## Version 1.0.0

- Proved the universal finite-$m_0$ exact differential identity $\Delta\gamma(m_0) = -2\sqrt{m_0}\,\gamma_{\mathrm{over}}'(m_0)/\gamma_{\mathrm{over}}(m_0) = -\frac{d}{ds}\ln\gamma_{\mathrm{over}}(s^2)$.
- Added exact rational verifier `verify_exact_gap_identity.py` and Figure 1.
