# Changelog

## Version 1.0.1 — January 2, 2027
- Added explicit prior-work attribution to Gross (1956), Federgruen and Groenevelt (1986), Ibaraki and Katoh (1988), and Frederickson and Johnson (1982) for the discrete convex resource-allocation optimality condition and selection-based algorithms.
- Extended Theorem 1 to cover box-capped quadratic plaquette allocation with upper bounds $0 \le h_j \le u_j$ and exact rational weights (`fractions.Fraction`).
- Clarified in Section 4 (post-release review) that the exact integer separable convex minimum-cost flow formulation is solvable in polynomial time by classical capacity scaling (Minoux 1986; Ahuja, Magnanti, and Orlin 1993, Ch. 14), while Vegh (2016) provides a strongly polynomial algorithm for the continuous relaxation.
- Upgraded `verification/verify_self_w2_p01_oq10.py` with capped quadratic tests (including rational weights), linear KKT checks, interleaved 3D grid simulation, strict CLI validation (unknown arguments exit `2`), and tampered-allocation negative controls (`--negative 1|2|3`, exit `1`).
- Standardized author metadata, keywords, A4 layout, AI-use statement, and Concept/previous-version DOI links.

## Version 1.0.0 — December 19, 2026
- Initial public release covering exact integer plaquette allocation for heterogeneous error and fatigue weights in $k$-dimensional lockstep fault detours.
