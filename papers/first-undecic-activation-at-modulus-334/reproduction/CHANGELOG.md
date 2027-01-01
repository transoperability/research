# Changelog

## 1.0.1 — 2027-01-01
- Shortened title to 7 words ("Undecic truncation and Gauss-factorial balance modulo 3^(34)") across `paper/main.tex`, PDF metadata, `README.md`, and `CITATION.cff` to satisfy pre-flight readability rules.
- Corrected Cosgrave–Dilcher bibliographic entry to *Amer. Math. Monthly* **118** (2011), no. 9, 812–829 with `doi:10.4169/amer.math.monthly.118.09.812`.
- Added an `Acknowledgments` section and removed priority phrasing in the Key idea box, Open Questions, Theorem 1, and Figure 1 caption.
- Corrected `c_11` from a false equality to the congruence `c_11 ≡ 2 * 3^30 (mod 3^31)` and stated the exact rational `c_11 = 3^30 * 4199 / 256` in abstract, theorem, and verifier.
- Corrected abstract formula for `q_k` from `mod 3^(k-3)` to `mod 3^31` and clarified `3^31 = 3^34 / 27`.
- Added a self-contained Definitions box in Section 1 covering `S_k`, `T_k`, `q_k`, `Q_3`, `y_k`, `gamma_k`, `D_k`, `t_m(k)`, `P_B(0)`, `S_1`, `e_2`, `d_33`, `u_27`, base block `m=122`, and twin-grid offsets.
- Declared explicit verification scope: finite certification on `0 <= k < 120` vs. conditional outputs of the fast evaluator (`k in {48,80,119}` cross-checked), and marked `m=22` vanishing as trivial modulo `3^34`.
- Upgraded verifier to use full rational valuation `v3_frac`, renamed `c_11_eq_2_3p30` to `c_11_congruent_2_3p30_mod_3p31`, added `c_11_exact_rational`, added `--negative 1|2|3` mutation modes (exit 1), and rejected unknown arguments (exit 2).
