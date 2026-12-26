# Verification record for full-rule observability

The manuscript derives the all-arbitrary diagonal test for the stated pressure–flow patterns and applies standard zero forcing to the once-subdivided pipe graph. The Lean source checks the coloring implication and the small subdivided-star cases. The general star count follows from the tree path-cover identity.

The archived Hanoi graph has an exact minimum of five. The verifier partitions its edges into the archived chains, compares the regenerated 29-vertex reduction, exhausts 23,751 seed sets of size four and checks the five-sensor placement on the uncontracted graph. Catral et al., Proposition 1.6, justifies the degree-two expansions used to transfer the lower bound.

On the other archived graphs the checker establishes these upper bounds: AnyTown_base 22, AnyTown_exeter 24, Net3 38, D-town 131, and L-TOWN 181. It checks separate depth-first leaf sets on the archived D-town and L-TOWN graphs. These leaf sets match the sizes 131 and 162 reported for benchmark names in van Gemert et al., Table I, and fail zero forcing on the archived graphs. The exact published placements and the vertex correspondence have not been established.

Earlier solver records report optima 5, 22, 24 and 38 and reduced-graph lower bounds 130 and 161. The solver model, version, settings and logs are unavailable in this archive. The independent minimum proof here uses the Hanoi exhaustion, and the other reported lower bounds remain unverified.
