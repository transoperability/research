# Verification Mapping — `XOR_BN_EVEN_2MOD4_INFINITE`

STATUS: COMPLETE

- **Lean 4 (`Init`, `-DwarningAsError=true`, `0 sorryAx`) <-> Proof & Checker Correspondence (`C1`, `C2`):**
  - `VitaXorBnEven2Mod4.even_2mod4_green_sq_universal` <-> Section 1 universal even-$k$ nilpotent Green law $M_A^2 = P^2 + I$ on $\mathbb{F}_2[\mathbb{Z}_{2r}]$ <-> `verify_nilpotent_sq_and_green()`.
  - `VitaXorBnEven2Mod4.k6_cof2_period_safe` <-> Section 2–3 rank-1 edge-swap surgery `comb = [1, 2]`, `swap = (0, 1, 4, 5)` over $\mathbb{F}_2[x]$ (`cof_{0,2} = 1347`, $\mathrm{ord}_{1347}(x+1) = 341$, $0/341$ zeros of $\chi_M$) <-> `verify_symbolic_k6()` & Bareiss $\mathbb{F}_2[x]$ determinant exact match at $r = 11, 13, 15, 17$.
  - `VitaXorBnEven2Mod4.k6_n14_verified`, `VitaXorBnEven2Mod4.k6_n18_verified` <-> exact $6$-regularity and Krylov full-rank dual-basis certificates for boundaries $r = 7$ ($n = 14$) and $r = 9$ ($n = 18$) <-> `verify_small_boundaries()` and `verify_even_census_and_controls()` (`census=70/70`, `posctrl=2/2`, `negctrl=4/4`).
