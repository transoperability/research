# Scope of the checks

The paper proves the sharp bound analytically. For the unweighted sum of squared residuals, the largest discrepancy per observation over the admissible integer models is $(M+\eta)^2-\max(M-\eta,0)^2$. The script verify_sharp_residual_bound.py tests all 225 combinations of integers $0\le M,\eta\le14$ and both equality examples.

## PlateauIdentifiability.lean

- ideal_plateau_zero_sep establishes residual invariance on a constant plateau.
- eta_plateau_residual_bound establishes the earlier estimate $4n\eta(M+\eta)$.
- shift_stays_inside_plateau gives containment in $[a,b]$ for dates initially in $[a,a+L]$ when $\delta\ge0$ and $L+\delta\le b-a$.
- span_gt_width_exits_plateau rules out containment if the endpoint separation exceeds the interval width.
- order_only_allows_full_plateau_slide concerns one date between two fixed anchors that strictly flank the entire plateau.

## Numerical checks

The two benchmark scripts verify 36 cells with 20 trials each, 108 profile medians and two shifted placements. PlateauBenchmarkLiterals.lean checks the recorded values and comparisons. The weighted IntCal20 calculations use a separate score from the integer theorem.
