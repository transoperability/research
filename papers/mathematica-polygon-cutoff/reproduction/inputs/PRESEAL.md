# PRESEAL — MATHEMATICA_POLYGON_CUTOFF

Target anchor: arXiv:2611.38615v1 ("Exact Completion of Locally Few-Distance Sets in Odd Regular Polygons", Jeonghwan Lee, KAIST, Nov 28, 2026), Theorem S8.2 and Proposition S8.1.

## Falsifiable Pre-Computation Predictions
- P1 (Unrestricted coprime 3-fibre theorem): For any odd positive integers `q, r` with `gcd(q, r) = 1`, `3` dividing neither `q` nor `r`, and `B_2 = {(i mod q, i mod r, 2) : 0 <= i < max(q, r)}`, the union `B = B_0 union B_1 union B_2` in `Z_q x Z_r x Z_3 ~ Z_{3qr}` satisfies `B + B = Z_{3qr}` with size `u_0 = q + r + max(q, r)` and odd modulus `M_0 = 3*q*r`.
- P2 (Uniform analytic cutoff reduction `t >= 79`): Using explicit coprime pairs `(q, r)` from the four residue families:
  - `(6m + 1, 6m - 1)` -> `u_0 = 18m + 1`, `M_0 = 108m^2 - 3`
  - `(6m + 1, 6m - 5)` -> `u_0 = 18m - 3`, `M_0 = 108m^2 - 72m - 15` (wait: check `gcd(6m+1, 6m-5) = gcd(6m+1, 6) = 1`!)
  - `(6m + 5, 6m + 1)` -> `u_0 = 18m + 11`, `M_0 = 108m^2 + 108m + 15` (`gcd(6m+5, 6m+1) = gcd(6m+1, 4) = 1`)
  - `(6m + 7, 6m + 1)` -> `u_0 = 18m + 15`, `M_0 = 108m^2 + 144m + 21` (`gcd(6m+7, 6m+1) = gcd(6m+1, 6) = 1`)
  every integer `u >= 81` (`t = u - 2 >= 79`) lies within padding slack `<= 4` (`u - u_0 in {0, 1, 2, 3, 4}` for `u >= 87`, and checked explicitly for `81 <= u <= 157`), forcing `n_0 = M_0 - u > max(6*t, (t+4)*(t+3)/4)`, thereby proving `F(t) = S_odd(t + 2) - (t + 2)` for every integer `t >= 79` (sharpening Lee's Theorem S8.2 cutoff `t >= 156` by 77 values).
- P3 (Additional sub-cutoff closures & strict cover witnesses): Explicit coprime 3-fibre/2-fibre sum covers also satisfy the Proposition S8.1 / Corollary 5.4 bound for all `t in {35, 36, 45, 46, 49, 53..56, 61..77}` (25 extra values below `t = 79`), leaving only `18` values in `[35, 78]` open (`{37..44, 47, 48, 50..52, 57..60, 78}`). Furthermore, strict sum-cover SAT checks test `(19, 7)` and `(23, 8)` (predicted UNSAT) and `(13, 6)` (predicted SAT witness `{0, 1, 3, 5, 7, 8}`).
- P4 (Verification): Standalone pure-stdlib Python `-I -B -O` checker and `Init`-only Lean 4.35.0 formal proof (`0 sorryAx`, standard axioms `[propext]`/`[propext, Quot.sound]`) verify P1-P3 including `positive controls` (`t >= 156`, Fitch `(53, 12)`) and `>= 3 boundary checks`.
