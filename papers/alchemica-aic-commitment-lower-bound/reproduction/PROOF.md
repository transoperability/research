# Proof and verification

## Reference-state lower bound

For the stopped Q_0 path, integrate the hazard of the first Q_1 mark times
the appropriate continuation probability and discard the survival factor.
With integrated total mark intensity at most M on every continuation state,
induction bounds the probability of j marks by (epsilon M)^j. The exit event
requires k total marks. Sum departure rates times continuation probabilities:
an unmarked departure has rate q_0(o) and requires k further marks, whereas a
marked departure has rate epsilon q_1(o) and requires k-1. Direct exit at
depth one is covered by the zeroth power. This bounds q(o) p_exit by
epsilon^k (q_0(o) M^k + q_1(o) M^(k-1)). The expected holding time accumulated
at o through the geometric sequence of excursions is 1/(q(o) p_exit).
If exit has positive probability of never occurring, the expectation is
infinite. This is a conditional CTMC proof; the uncapped controller's
satisfaction of the occupation bound is open.

## 3. Formal & Exact Verification
- **Lean 4 (`Init`-only, `-DwarningAsError=true`, `0 sorry`):** [AicCommitmentLowerBound.lean](verification/AicCommitmentLowerBound.lean) proves `annihilation_nonpos`, `aic_linear_drift_bound`, `mark_counting_cascade_bound`, and `geometric_excursion_lower_bound`.
- **Exact Rational Python (`-I -B -O`, 0 floats, 0 asserts):** [verify_aic_commitment.py](verification/verify_aic_commitment.py) passes `2712/2712` exact `Fraction` checks: drift bounds for $m=1,2,3,4$ and exact backward-equation exit times on $N_{\text{cap}}=4$ truncated AIC-switch chains for $k=1,2$ and $\eps \in \{1/8, 1/16, 1/32, 1/64\}$ ($\eps^1 \mathbb{E}[T] = 1.0$, $\eps^2 \mathbb{E}[T] \in \{1.25, 1.125, 1.0625, 1.03125\}$).

