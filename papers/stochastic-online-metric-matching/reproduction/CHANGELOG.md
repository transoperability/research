## 1.0.1 — 2026-12-25

- **CRITICAL / Rigor repairs from post-release review of v1.0.0 (`doi:10.5281/zenodo.25614914`):**
  1. Corrected GGPW 2019 (`arXiv:1904.09284`) tree metric competitive ratio from `4` (and derived `9`/`17`) to `9` for line and tree metrics under uniform requests; removed unverified `6\rho+1` Harada claim pending primary-page check.
  2. Restored the cap `\min\{1, \cdot\}` in the definition of the equal-step envelope `E(x)` (matching `check_independent_metric.py`'s `env()`), noting that without the cap `E(0)=2` and `\int E = 4.948\ldots`. Weakened the `4.56204` claim to state clearly that the two-inequality satisfaction is currently checked only for `n = 45` (all-`n` proof remains open).
  3. Defined `e := 1/2601` (not Euler's number) in Case 3 of Theorem 3(a), corrected the upper bound from `< 3.72 = 4C/5` to `= 4.64797... < 4.65 = C` (margin `0.00203`; `3.71797... < 3.72` applies when excluding `C/5`), and flagged block-decomposition/threshold derivations as future expanded text.
  4. Corrected the Gaussian scaling derivation of `1 + \pi/2`: `\mathrm{Var}(r-s) \sim mt(2-t)/2` and `\int_0^1 \sqrt{(2-t)/t}\,dt = 1 + \pi/2` with no extra leading term, noting the dominated-convergence gap near `t \to 0`.
  5. Corrected bibliography titles and author initials for `SYY2024`, `FK2026`, `FMV2026`, and `Harada2026`.
  6. Recast the single-sided growth bound remark as an explicit conjecture with a complete definition of `c_j`.
- **Additional polish:** Explicit `2c+1 = 10.3`, `4c+3 = 21.6`, `8c+5 = 42.2` conversion formulas; degenerate case `a_k > 0` note in Theorem 1; added Open Question (4) on envelope optimality; cleaned `pdfkeywords`; added `transoperability.org` alongside `transoperability.com`; fixed `Overfull \hbox`.

# Changelog

## 1.0.0 — 2026-12-24
- Initial release of the short research note on stochastic online metric matching constants following Bansal, Gollapudi, Jabbarzade, Panigrahi, Purohit, and Roghani (arXiv:2612.12210v1).
- General metrics: refined harmonic summation `T_n <= (93/20) a_n = 4.65 a_n` (Soar 10.3, Fair-Bias 21.6, Empirical-Fair-Bias 42.2); two-inequality envelope integral limit ~4.56204 (rational bracket `4.549 < int E < 4.575`).
- Tree metrics (including lines, stars, uniform metrics; excluding general L1 metrics as shown by C_4): edge decomposition, `a_{k+1}/a_k >= (2k+1)/(2k)` (equality at `p = 1/2`), `T_n < 2 a_n`, and `Soar <= 5 OPT` for arbitrary known `mu`.
- Balanced two-point metric lower bound: `Soar / OPT -> 1 + pi/2 ≈ 2.57080`.
- Single-sided growth bound: `(H_k - H_j + 1) c_j <= a_k`.
- Patched Test 4.9 in `verify_metric_matching.py` and `.c` with rigorous 4-term + geometric-tail upper bound on `ln(21/10) ≈ 0.741937 < 0.742` and added left endpoints for Cases 2a and 2b; relabeled `C_5` in Suite 6 as a small non-tree metric (noting it is L1-embeddable); renamed `thm10_l1_competitive_reductions` to `thm10_tree_competitive_reductions` in `metric_matching.lean`.
