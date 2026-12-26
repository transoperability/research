# PREDICTIONS — `METRIC_DISTORTION_M4`

1. Full `m = 4` minimax uniform-2 distortion under `max_plu <= 1/3` in `M_4` lies strictly below `29/10 = 2.90` (provisional MILP on `8` seed cuts suggests `<= 2.75`), whereas `proj3_best` without `M_3` member/singleton projections fails `>= 3.00`.
2. CDCL-modulo-Farkas + `3`-candidate `M_3` star-ray reduction (`m3_ray7_bound_*`) transfers directly to `m = 5` (`Delta_119`, `120` columns) with cut projections onto `3`- and `4`-candidate sub-metrics.
