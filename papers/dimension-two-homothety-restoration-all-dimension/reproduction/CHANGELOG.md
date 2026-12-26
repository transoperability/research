# Changelog

## 1.0.0-rc1
- Relaxed the `d = 3` dimension restriction of `C_3 = [-1,1]^3` to arbitrary dimension `d >= 2` on `C_d = [-1,1]^d` under `P = (t, 0, ..., 0)`.
- Proved universal origin contraction `D_0^2(C_d) = (1/d)C_d` and `D_0^4(C_d) = (1/d^2)C_d` for all `d >= 2`.
- Proved universal 2-step frustum asymmetry `w_-(t) - w_+(t) = 4t / ((1+(d-1)(1-t)^2)(1+(d-1)(1+t)^2))` for all `d >= 2`.
- Proved exact 4-step square restoration at `d = 2` and all-dimension `d >= 3` symmetry breaking via the factored rational formula containing `(d - 2)`.
- Verified 81 exact rational cases (`d = 2..10`, 9 `t`-samples) and 2 negative controls in `evidence/verify.py`.
