# Changelog

## 1.0.0 (January 1, 2027)
- Revision following post-release review (round 2):
  - Added the Normalization to Clifford checks step at the start of the proof of Theorem 3, reducing arbitrary index-2 and index-3 normal Pauli extensions to Clifford checks by local unitaries and freezing any diagonal order-3 qubit.
  - Corrected Theorem 3 Part B to distinguish the order-3 Clifford C satisfying CXC^dagger=Y, CYC^dagger=Z, CZC^dagger=X from its eigenbasis form diag(omega, omega^2), and clarified the eigenbasis conjugation yielding M_0, M_1, M_2.
- Revision following post-release review (round 1):
  - Updated Section 6 Open Question 1 to note Omland's distance-2 S_3 example Q_n and restrict the open question to distance d >= 3.
  - Tightened the Key idea box to state the dim V > K_P(n,d) hypothesis, scope the defect <= 1 statement to two axis-type qubits or three dihedral qubits sharing an orientation character, and match Open Question 1.
  - Added the nonvanishing hypothesis P_{V_0} A P_{V_0} != 0 to Lemma 2's tensor-factor statement and verified it explicitly in Theorem 3 Parts A and B; changed "identical to" to "all of which are detected by" for (m=2, s in {0,2}).
  - Tightened the Section 1 definition of nondegenerate to P_V E P_V = 0 for every non-identity Pauli error E of weight 1 <= wt(E) < d.
  - Standardized the closing AI-use paragraph format.
- Initial release covering the strict Pauli closure half-bound (Theorem 1), detected-Pauli transfer lemma (Lemma 2), complete index-2 and index-3 single-generator Clifford extension classification (Theorem 3), defect <= 1 pair-axis and triple-dihedral commutant constraints (Theorem 5), weight-2 SWAP and homogeneous symmetric-subspace bounds (Theorem 7, Corollary 8), and deterministic pure-integer Python verifier.
- Compiled PDF (7 pp. A4, zero LaTeX errors, zero undefined references, zero overfull boxes).
