# Changelog

## 1.0.0 — 2026-12-24
- Initial release of the short research note on stochastic online metric matching constants following Bansal, Gollapudi, Jabbarzade, Panigrahi, Purohit, and Roghani (arXiv:2612.12210v1).
- General metrics: refined harmonic summation `T_n <= (93/20) a_n = 4.65 a_n` (Soar 10.3, Fair-Bias 21.6, Empirical-Fair-Bias 42.2); two-inequality envelope integral limit ~4.56204 (rational bracket `4.549 < int E < 4.575`).
- Tree metrics (including lines, stars, uniform metrics; excluding general L1 metrics as shown by C_4): edge decomposition, `a_{k+1}/a_k >= (2k+1)/(2k)` (equality at `p = 1/2`), `T_n < 2 a_n`, and `Soar <= 5 OPT` for arbitrary known `mu`.
- Balanced two-point metric lower bound: `Soar / OPT -> 1 + pi/2 ≈ 2.57080`.
- Single-sided growth bound: `(H_k - H_j + 1) c_j <= a_k`.
- Patched Test 4.9 in `verify_metric_matching.py` and `.c` with rigorous 4-term + geometric-tail upper bound on `ln(21/10) ≈ 0.741937 < 0.742` and added left endpoints for Cases 2a and 2b; relabeled `C_5` in Suite 6 as a small non-tree metric (noting it is L1-embeddable); renamed `thm10_l1_competitive_reductions` to `thm10_tree_competitive_reductions` in `metric_matching.lean`.
