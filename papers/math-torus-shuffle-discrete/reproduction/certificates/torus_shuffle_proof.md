# Guide to the proof and the supporting computations

The paper in paper/main.pdf supplies the proofs. The archive contains the displacement and arithmetic lemmas, the finite-board checker and its input vectors, and the return enumeration.

For the exact integer certificates, use the two listings printed with SHA-256 digests in the paper. The first checks polynomial identities on 24, 9 and 72 states and total-variation crossings at steps 6, 12 and 23. The second checks vectors on 84 alternating coordinates and 1,680 colourings. See verification/mapping_math_torus_shuffle.md for the scope of each calculation.

The full-board second eigenvalue at size three is bounded below by the alternating witness. Its exact value is not certified. The appendix distinguishes a comparison for the non-lazy chain from a bound with an explicit constant.
