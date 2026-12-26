# Lean 4.35.0 mapping for the scaled inequalities

STATUS: COMPLETE

- C1: voter_pair_triangle_le3 and random_dictatorship_le_3_scaled prove the scaled averaging bound from the listed triangle and weight hypotheses. hypersimplex_cap_half and mix_distortion_lt_3 prove the cap and mixture bounds from their scaled hypotheses. hypersimplex_step_invariant proves the local residual cap given the ordering and step-size inequalities.
- C2: distinct2_unbounded_barrier proves the scaled inequality for cost numerators 2, 2(k+2), 2(k+2) under the probability cap.
- C3: the Python checker generates the exact metric instances and recomputes the finite tables and witness comparisons.

The manuscript supplies the metric realization, the choice and termination of the subtraction steps, the cited base guarantees and the weight approximation proof. The Lean file imports Init and checks scaled algebraic statements.
