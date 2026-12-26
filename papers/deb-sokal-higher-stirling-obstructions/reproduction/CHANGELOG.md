# Changelog

## 1.0.1 — December 24, 2026
- Post-release review delta repairs addressing all 6 required items (1 critical):
  - Theorem 2 (non-TP proof): replaced the identically zero minor expression with the exact minor on rows {2,3} and columns {0,1} of the reversed triangles, added the four closed-form entries and exact proportionality between cycle and subset minors, and noted the positive r=3 values (+70 and +3,360).
  - Theorem 4 (derivative phase transitions & power-sum proof): added an explicit proof with closed forms for e_1..e_4, Newton identities for p_2..p_4, and the explicit degree-8 positive polynomial P_CS(m+4).
  - Theorem 5 (Hermite thresholds): added explicit Delta_1, Delta_2, Delta_3 sign grounds, clarified the Hermite signature link between sign changes and distinct conjugate pairs, and specified the separate domains of P_H4(m+5) (n>=5) and P_H5(m+8) (n>=8).
  - Verification Overview (`tab:verifiers`): clarified that the ISO C99 programs cross-check subranges (`r<=15`, `r=3` Hurwitz `n<=16`, etc.).
  - Lean 4 scope: narrowed wording to "core algebraic certificates (shifted-polynomial positivity and factorial inequalities)" and added Lean 4 reproduction commands to `README.md`.
  - Updated `README.md` status to reflect published v1.0.0 DOI `10.5281/zenodo.25556548`, added `www.transoperability.org` to Page 1 author block, and changed "minimal failure witnesses" to "failure witnesses" in Theorem 6.
- All 3 Python verifiers, 3 ISO C99 verifiers, and 3 Lean 4 modules unchanged.

## 1.0.0 — December 23, 2026
- Initial release synthesizing exact-rational theorems on higher-order Stirling cycle and subset triangles (following Deb & Sokal, arXiv:2507.18959v1, and aligning priority with Chen & Wang, arXiv:2610.09362v1).
- Included 3 exact-rational Python 3 verifiers, 3 arbitrary-precision ISO C99 verifiers, and 3 pure-`Init` Lean 4 proof modules.
- Framed Hurwitz (left-half-plane) failure results explicitly for all `r >= 4`, noting that Deb & Sokal state Conjectures 7.5 and 7.7 only for `r = 3` (certified through `n = 45`).
