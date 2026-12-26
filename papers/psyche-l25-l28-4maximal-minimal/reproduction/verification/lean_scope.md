# Lean 4.35.0 scope

Run `lean -DwarningAsError=true verification/FourMaximalNerves.lean` from the archive root.

- `l27_triple_general` takes a system of four Boolean predicates on an arbitrary type, nonempty specified triple intersections and the empty quadruple-intersection condition. It proves nonempty intersections for any three pairwise distinct indices.
- `l27_pair_not_sub_third`, on four pairwise distinct indices, gives an element in the first two predicates and outside the third. `l27_triple_link_c3` gives an element in the first three and outside the fourth, plus an element of the first two outside the third. The paper uses permutations of the indices to obtain all residual intersections and then applies the nerve lemma.
- The finite L28 block uses bit order 6, 7, 10, 11, 12, 13, 15. It checks the quadruple intersection, three codeword identities, and the absence of a Boolean sprocket over the fourteen nonempty facet-intersection masks in each of the six roles. The empty word satisfies the codeword identities directly. The arrangement, the finite wheel classes and the topological and convexity conclusions use the accompanying program and manuscript proofs.

The module's first three axiom reports list propext and Quot.sound. The fourth, for the Boolean sprocket search, lists propext.
