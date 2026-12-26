# Mapping — MATHEMATICA_BERLEKAMP_V22

- **Exact GS-Residual Identity (`m = 4v, n = m - 3, c_0 in {12, 16}`):**
  For any normalized `m x m` Hadamard matrix `H` with 3 deleted rows `R` and 3 deleted columns `D`, let `U_i = prod_{d in D} H_{i,d}`, `V_j = prod_{r in R} H_{r,j}`, `s_x = prod_{i not in R} x_i`, `s_y = prod_{j not in D} y_j`, and `sig = s_x s_y in {-1, +1}`. Define integer residuals `b_i = ((H y_0)_i - c_0 x_{0,i} - s_y U_i)/4` and `a_j = ((H^T x_0)_j - c_0 y_{0,j} - s_x V_j)/4`. Then:
  - `sum_j (2 a_j^2 + s_x V_j a_j) = sum_i (2 b_i^2 + s_y U_i b_i) = K = ((c_0^2 + m)n - 2 c_0 T - m)/8`.
  - Kept-row/column tolerance is `eps_kept = |m - c_0^2| / 4`:
    - `n = 145, m = 148, c_0 = 12`: `eps_kept = |148 - 144|/4 = 1`, `K(1753) = 15`.
    - `n = 253, m = 256, c_0 = 16`: `eps_kept = |256 - 256|/4 = 0`, `K(4039) = 4`.
  - Cutoff: for `|a| >= 4`, `2 a^2 - |a| >= 28 > 15 >= K`, so only `a_j, b_i in {-3, -2, -1, 0, 1, 2, 3}` are admissible.
- **Standalone Verification:** `verification/verify_berlekamp_v22.py` reconstructs `H_{148}` and `H_{256}`, verifies `H H^T = m I`, evaluates the pure-integer Farkas duals in `witnesses/n145_farkas_1751.json` and `witnesses/n253_farkas_4037.json`, verifies `POSCTRL`s on `A_{145}` and `A_{253}`, and checks 6 adversarial `NEGCTRL`s.
