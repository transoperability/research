# Changelog

## 1.0.1 (2026-12-17)
- Corrected homogeneity degree in the proofs of Theorems 3 and 4 from degree 12 to degree 6 in $(x_1, y_1)$ (degree 12 in the masses), with exponent $(1-\tilde{\delta}_2)^6$, and noted nondegenerate witnesses correspond to $\tilde{\delta}_2 \neq 1$.
- Added an Open questions section (5 items).
- Moved negative control NC3 in `evidence/verify.py` off the Diagram 79 witness line from `(51, 0)` to `(52, 0)` at $t_0 = -2$.
- Updated `RUN_RECORD.md` to match the exact TeX engine used to build `paper/main.pdf`.

## 1.0.0 (2026-12-16)
- Proved exact 36-line Sylvester resultant factorization on the collapse hyperplane $\tilde{\delta}_2 = 1$ and verified Diagram 5 collapse witness `(2,4,3)`.
- Proved the level-2 bridge obstruction ($R \sim (m_{1,B}m_{1,C}m_{2,B}m_{2,C})^{36}\tilde{\delta}_1^{36} \neq 0$) via exact Bareiss determinants.
- Constructed infinite integer witness lines for Diagram 5 ($\tilde{\delta}_1 = 48 - 49\tilde{\delta}_2$, $t_0=1$) and Diagram 79 ($\tilde{\delta}_1 = 51 - 49\tilde{\delta}_2$, $t_0=-2$).
