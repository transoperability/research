# Checked polygonal relative-equilibrium results

The exact rational replay applies Hu and Wu's stiffness formulas (arXiv:2611.40162v1).
The mode-one tests cover four finite polygons (`n = 3, 4, 5, 6`). The mode-three tests cover all 93 finite
polygons from `7` through `99` (plus `n = 100` as a Lemma C.2 control), with shifted determinant
\(\det(H(m_T)+I/8)\) positive through `66` and negative from `67`. Across the replay there are `112` passing checks.

At the mode-three sign change:
- For `n = 66`, \(\det(H(m_T)+I/8) \in [29/50000, 581/1000000]\), preserving positivity under any additive error \(|\Delta| < 29/50000\).
- For `n = 67`, \(\det(H(m_T)+I/8) \in [-3637/1000000, -909/250000]\), preserving negativity under any additive error \(|\Delta| < 909/250000\).
- At the exceptional mass for the mode-three polygon of size `31`, the exact rounded first residual has `P1(1,1) = 20003133873/62500000000`.

The Lean coefficient certificate establishes the universal Padé comparison (for all `k >= 2` and `0 < eta <= 1`)
used to transfer the Sturm sign to the second residual. The Sturm estimates concern the positive Fourier sector
and the finite blocks specified in the paper. The resonance accumulation for sizes `67–99` follows by applying
Hu and Wu's Lemma 8.5 and Proposition 8.2 to the verified finite stiffness bounds, whereas `n >= 100` is covered
by Hu and Wu's general Theorem D(3b). The interval between the exceptional and decoupling masses in the higher
complex modes (`4 <= l < n/2`) has positive stiffness by convexity in reciprocal shifted mass, and Proposition 8.7
supplies periodic coercivity there.
