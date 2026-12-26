# Scope and verification

The half-period permutation for order 8t preserves the incidence relation on translate indices and covered points. Lean checks the modular incidence identities, primitivity and the affine obstruction for every integer t at least two. The paper applies these to the nerve facets.

For odd m at least three, the defining sets on m cubed points have common full residue class 1 modulo m squared. Their other points are 0 and m on one side, 0 and m+m squared on the other. The common permutation sends mq+r to m(1+m)q+r modulo m cubed. It fixes the residue modulo m squared and acts on same-class differences by 1+m, giving exact incidence agreement. Mapping the full common class forces u+v congruent to 1 modulo m squared for a possible affine equivalence. The two ordered matches of the remaining pair give residues 1+m and -1, respectively, which excludes affine equivalence. Lean checks the order-27 case and the exact Python replay tests 27, 125, 343, and 729.

The cyclic gap compositions recover the defining set by partial sums, so a unit transform would give an affine map. These examples disprove the only-if direction of Corollary 4.1 of arXiv:2604.02373v2. The order-eight tetrachord pair is due to Wiedemann and Zieve, arXiv:0706.1567. The Python primitive enumeration covers all sizes at orders 2 to 15. At order 16 it finds two pairs of size five and five of size seven, with the corresponding complement counts. The order-eight free example is outside the primitive enumeration.

For squarefree n with gcd(n, phi(n)) equal to one, the symmetric relation of ordered facets and Pálfy's cyclic isomorphism theorem rule out such a pair. Other squarefree orders remain open in the paper.
