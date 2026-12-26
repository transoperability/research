# Changelog

## Version 1.0.2 (December 2026)

Revisions following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25550477`; concept `doi:10.5281/zenodo.25527905`):

1. **Theorem 5 (item 2 and proof), Abstract, and Introduction (item 5):** Added the explicit finite-dimensional inner-mode Jacobian surjectivity hypothesis on rational modes supported in `xi in [0, x_1]` for exact finite point timing/flux calibration matching, clarified that outer-band linear primary stellar observables depend on `eta` only through `{x_1 < xi(t) < x_2}`, closed the proof via the implicit function theorem plus an `O(e^{-cn})` readjustment of the outer coefficients, and scoped the Abstract to sufficiently small `lambda - 1` on a compact protected set.
2. **Theorem 4 (proof):** Replaced the brief prime-degree step with the explicit infinite-collision non-birationality argument (`C(U, Utilde) != C(s)` and prime index `[C(s) : C(U)] = 3` forcing `Utilde = h(U)`), stated the `S_9` continuation for `Vtilde = k(V)` and finite-mass asymptotics `Utilde, Vtilde = s + O(1/s)` explicitly.
3. **Prior-work attribution and references:** Added P. Schneider (2014, *Astronomy & Astrophysics* 568, L2, `doi:10.1051/0004-6361/201424450`) and J. Liesenborgs, S. De Rijcke, H. Dejonghe, and P. Bekaert (2008, *Monthly Notices of the Royal Astronomical Society* 386(1):307–312, `doi:10.1111/j.1365-2966.2008.13026.x`) to the Introduction, Acknowledgements, and References, and updated F. Pakovich to *Journal d'Analyse Mathématique* 156(1):213–251 (2025).
4. **Proof and presentation refinements:** Added `p`-integrality and evenness notes in Theorem 1, regular-sheet extension and rationality details in Theorem 2, nonconstancy and off-diagonal intersection notes in Theorem 3, sign-bracket verifier citation in Example 1, a fourth open question on finite certificates for calibration Jacobian surjectivity, aligned negative-control numbering in Section 6 with verifier output, standardized `Use of AI tools`, and unified manifest naming (`SHA256SUMS.txt`). The verification script `verification/verify_delay_fiber_rigidity.py` is byte-identical to Version 1.0.1.

## Version 1.0.1 (December 2026)

Revisions following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25527906`).

## Version 1.0.0 (December 2026)

Initial release (`doi:10.5281/zenodo.25527906`).
