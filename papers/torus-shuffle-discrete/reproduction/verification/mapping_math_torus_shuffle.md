# What the checks establish

- The proof supplies the board trajectories. Lean checks the displacement implication, two elementary inequalities in n and the final integer comparisons of eigenvalues.
- The odd-return program enumerates signed returns for n = 3 and 5. The proof in Corollary 1 covers every odd n at least 3.
- The listing finite_checks.py in the paper checks the three characteristic polynomials and the three total-variation thresholds by integer arithmetic. The baseline program uses floating point for the spectral comparisons at sizes two and three and for mixing at size three.
- The listing eigenvector_checks.py and the baseline program check the alternating and colour eigenvectors. The eigenvalue (7 + sqrt(145))/24 exceeds the second one-card eigenvalue. It is a lower bound for the second full-board eigenvalue. Equality is open in this analysis.
