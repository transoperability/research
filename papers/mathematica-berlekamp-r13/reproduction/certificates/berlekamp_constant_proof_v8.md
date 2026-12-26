# Unconditional Global Gale-Berlekamp Bound `1023 / 101^{3/2} ≈ 1.00784460` (`MATHEMATICA_BERLEKAMP_R13` v8)

## Scope & Terminology Repair
1. Following (`2026-12-01 19:00 KST`), prior witness upper bounds at `n = 21` (`97` from `R_21 >= 172`) are explicit single-witness bounds, **not** exact minimax values `G_21`.
2. Direct `2^{20}` / `2^{21}` Gray-code enumeration of 's leading-principal minors `A_21` and `A_22` of `P1(11) \otimes H_2` (`24 x 24`) establishes:
 - `G_21 <= 93` (`R_21 >= 174`, `SHA256 = 85379c77bf2ef2a77eeffcba1a22db8cdcacc974590ebf5c2a6a7eee2c8f0f09`, `1,405` maximizers, ratio `0.96639351`),
 - `G_22 <= 98` (`R_22 >= 193`, `SHA256 = f4c6df62479eb69b1cf189f9d5290805bb6df2ca8cb19b5305da8fb1fd63c273`, `3,960` maximizers, ratio `0.94971228`).
3. Every `1 <= n <= 20` witness bound satisfies `G_n / n^{3/2} <= 1 < 1.00784460`.
4. Across `23 <= n <= 188`, the global maximum is **`n = 101` (`G_101 <= 1023`, `1023 / 101^{3/2} = 1.0078445996`)**, strictly beating `sqrt(64/63) ≈ 1.00790526` and `v7` (`97 / 21^{3/2} ≈ 1.00795883`).
5. Across `189 <= n <= 664`, `dec_gub(n)` yields `G_189 <= 2617` (`1.007189`, via odd parity `189^2 mod 2 = 1` + `G_189^2 <= 192 * 189^2`), `G_190^2 <= 192 * 190^2` (`1.00525`), and for ALL `191 <= n <= 664` even continuous Cauchy-Schwarz `G_n^2 <= (n + 3) n^2` satisfies `101^3 (n + 3) <= 1023^2 n` (`dec_gub` peak `n = 221 <= 3307`, `1.006574`).
6. Across `n >= 665`, dyadic tensor-Hadamard Cauchy-Schwarz gives `G_n^2 <= (84/83) n^3` and `101^3 * 84 <= 1023^2 * 83` (`86,545,284 <= 86,861,907`).

Therefore unconditionally (assuming Hadamard existence for `4m <= 664`, as in v5/v6/v7):
$$101^3 \, G_n^2 \le 1023^2 \, n^3 \quad \forall n \ge 1.$$
