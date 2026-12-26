# Changelog

## Version 1.0.0

- Derived the exact closed-form generating function $h(u) = -(2/u)\ln(1-u) - 1/(1-u) - u/(1+u)$ with coefficients $h_0 = 1$ and $h_n = 2/(n+1) - 1 + (-1)^n$ ($n \ge 1$), unifying all logarithmic defect coefficients $b_{n-1}$ via $h_n = (n-1)b_{n-1}$ for $n \ge 2$.
- Established the exact logarithmic-derivative identity $\sum_{n=2}^{\infty} c_n u^n = u^2 \frac{d}{du}\ln h(u)$ and the exact all-order recurrence $c_n = (n-1)h_{n-1} - \sum_{j=1}^{n-2} h_j c_{n-j}$ ($n \ge 3$, $c_2 = -1$).
- Tabulated exact reduced rational coefficients through $c_{10} = -92287/1800$, confirming $c_5 = -163/45 = 12b_3 + 8b_2 + 4b_1 - 2b_1^2 - 1$ and strict negativity $c_n < 0$ for all $4 \le n \le 12$.
- Added exact rational verifier `verify_gap_recurrence.py` (pure `fractions.Fraction` and `sys`, dual-mode deterministic, `--negative` self-test).
- Added two-panel Figure 1 (`raw/fig1_gap_recurrence.png`).
