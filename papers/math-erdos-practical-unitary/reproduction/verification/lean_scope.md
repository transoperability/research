# Lean 4 Scope Mapping

STATUS: COMPLETE

- `stewart_unitary_full_cover`: certifies for all `q, S, x : Nat` with `1 <= q <= S + 1` and `x <= q*S + S` that `x = q*a + b` for some `a <= S, b <= S`.
- `non_unitary_two_unrepresentable`: certifies `4 <= 2^e` for all `e >= 2`, ruling out representing `2` by unitary divisors whenever `v_2(n) >= 2`.
- `bertrand_sylvester_squaring`: certifies `nk * nk < 2 * (nk * pnew)` whenever `1 <= nk` and `nk < 2 * pnew`.
- `sylvester_unitary_chain_check` & `sharp_constant_128x_witness`: certify exact Sylvester unitary-practical chain products `n_4 > 1024`, `n_5 > 2097152` and integer `128x` comparison.
