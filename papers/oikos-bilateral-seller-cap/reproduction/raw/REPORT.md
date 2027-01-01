# Seller-offering welfare at finite and arbitrary caps

Bellam, arXiv:2612.03036v1, Section 7 item 4, poses the seller-side question. Appendix C Theorem 13 gives the two-value benchmark.

The exact rational instance has 42 buyer values and 41 seller costs. On buyer-value caps its maximum welfare ratio is less than 0.785466. In each open gap the cap price competes with fixed offers, and welfare is constant between the points where profits tie. The verifier checks the interior ties and one midpoint per subinterval. The resulting all-cap maximum is less than 0.793291, with zero-profit offers declined. The continuous proposal 0.779187 fails on this instance and is withdrawn.

Choosing a cap whose residual tail integral is half the buyer's mean gives a half-welfare guarantee under the same convention. The proof uses the lower welfare estimate for cost strictly below the cap and relies on the stay-out convention at equality. Lean checks the supporting natural-number inequalities. Exact Fraction arithmetic checks the finite instance and the tie cases.
