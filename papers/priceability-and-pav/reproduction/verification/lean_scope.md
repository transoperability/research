# LEAN SCOPE — `PRICEABLE_MAX_PAV`

STATUS: COMPLETE

- Toolchain: Lean v4.35.0 (`Init`-only, `-DwarningAsError=true`, 0 sorry)
- Proved Theorems (`verification/PriceableMaxPav.lean`):
  1. `singleton_blocker_impossible_for_priceable`: Universally proves in cleared-denominator integer arithmetic (`forall n k u P R`) that no singleton blocking coalition (`|N_T| = 1`) can Hare-block any priceable committee for arbitrary `n, m, k`.
  2. `k9_m11_n227_strict_pmp_core_fail`: Kernel-verified (`decide`) across all `C(11, 9) = 55` committees of `n = 227, k = 9, m = 11`: proves `W = {0..8}` strictly maximizes PAV over all 55 committees, satisfies exact priceability at `p = 21/227` (`18+3=21, 80 >= 42, 40-21 <= 21`), and fails both Hare core (`9*101 >= 4*227`) and strict Droop core (`10*101 > 4*227`) via `T = {0,1,9,10}`.
  3. `k10_to_17_witnesses_certified`: Kernel-verified (`decide`) across all `k = 10..17` exact witnesses (`n = 360, 220, 132, 156, 182, 140, 185, 214`), establishing priceability and strict global PAV dominance over all `C(k+2, k)` committee orbits.
  4. `all_k_ge_18_universal_pmp_core_fail`: Universally proves (`forall k >= 18`) that `(w0, w1, w2) = (2k - 6, k - 1, 4)` (`n = 2k(k-1), m = k+2`) is priceable at `p = 1/k` (`r_i = 0`), fails Hare (`3/k >= 3/k`) and strict Droop (`3/k > 3/(k+1)`) core via `T = {0, k, k+1}`, and strictly beats all 4 competing committee shapes in `C([k+2], k)`.
- Axioms: `[propext, Quot.sound]` or no axioms (`0` sorry).
