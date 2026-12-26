# Lean 4 Scope Mapping

STATUS: COMPLETE

- `invariant_excess_sos` & `invariant_excess_nonneg`: certifies for all `p, q, d : Int` (`x = p/d, y = q/d`) that `(d^2 + 2*(p+q)^2)*d^2 - 16*p*q*(d^2 - p*q) = 2*(p-q)^2*d^2 + (d^2 - 4*p*q)^2 >= 0`, establishing `I(x,y) >= 16` in `{x,y > 0, xy < 1}`.
- `qrt_invariant_cleared`: certifies for all `x, y : Int` (and all `Q` by clearing denominators) the exact conservation identity `(1 + 2*(x+y)^2)*(2 + y^2) = (2*x + y)^2 + 2*(y*(2*x + y) + (1 - x*y))^2`, proving `I(y, (1-xy)/(2x+y)) = I(x, y)`.
- `orbit7_period6`, `mod7_denom_nonzero`, `mod7_avoids_conjugate_regular`: certifies for all `k : Nat` that the mod-7 QRT orbit from `(1/5, 1/2) mod 7 = (3, 4)` has nonzero denominators `2*x_k + y_k != 0 (mod 7)` for every `k`, is strictly 6-periodic, and never equals `(1, 1/2) mod 7 = (1, 4)`.
- `e22_witnesses_certified`: certifies by exact cross-multiplication (`decide`) that `P0=(429/4,-297/8)`, `P1=(276,-2916)`, `T=(132,396)`, `2T`, `3T`, `4T`, `5T=(2684/25,-5148/125)` lie on `E22`, that `P0 + T = P1` and `4T + T = 5T`, and that `2684 % 25 != 0`.
