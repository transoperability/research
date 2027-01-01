# Changelog

## Version 1.0.1 (January 1, 2027)

- Following a post-release review, replaced all raw source LaTeX labels with exact numbering from `arXiv:2612.49038v1` (Theorem 3.1, Theorem 3.4(b), Theorem 4.3, Lemma B.1, Lemma B.1(a), and Proposition D.4).
- Expanded Theorem 1 to state the complete closed-form arc and facet formulas for `0 < a < a_hi(L,0)` alongside Regime 0 and `M_L(pi) = T_L`, and replaced the proof outline with a complete upper-bound and primal-attainment proof (tail, ramp, arc, facet).
- Corrected the Abstract summary of Proposition D.4 to "with equality shown for theta <= pi/2" and clarified the scope of the width-2 zero-bias orthogonal MaxMin theorem (`theta != pi/2`, exact definition of `W_theta` and `sd W_theta`, capsule distance function outside the core box, and MaxMin with biases for capsules).
- Replaced the right-angle corner ReLU lower-bound derivation in Theorem 2(2) with the three-point orthogonal `(u,v)` proof giving ReLU depth `L >= 352` (at `L = 351` the bound exceeds `10^-3`).
- Quantified `x` in Theorem 3 as the centre of symmetry lying in the bounded centrally symmetric class region and added the complete proof that the deficit amplification factor exceeds `3x` for every `L >= 2`.
- Added a smallest worked example on page 1 (`L = 1`, `theta = 150 deg`: `3/8 = 0.375000` vs `0.377992`), four-part Open questions, Acknowledgments, and `arXiv:1811.05381` to the Anil et al. (2019) reference.

## Version 1.0.0 (December 31, 2026)

- Initial release establishing the sharp three-point supremum `M_L(theta)` across all depths `L >= 1` and all angles `theta in [0, pi]` (endpoints included) for elementwise 1-Lipschitz non-decreasing networks, width-2 orthogonal MaxMin depth `Theta(log(R/epsilon))` constructions for wedges and rounded hyperboxes/capsules, and the `2.7247x` to `4x` bounded-class certified-radius deficit sharpening.
- Packaged with pure integer Python verifier, byte-identical ISO C99 verifier, and pure `Init` Lean 4.35.0 algebraic core formalization.
