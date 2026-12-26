# Theorem-to-Code Audit Mapping (`APPT_M4_EXACT_AND_THRESHOLD`)

STATUS: COMPLETE

| Claim / Proof Component | Mathematical Object | Lean 4 `Init` Formalization (`proof_files/ApptM4ExactTheory.lean`) | Independent Python Zero-Trust Check (`verification/verify_appt_m4_exact.py`) |
|---|---|---|---|
| **C1a**: $P^{\mathrm{one}}(4n) > P^{\mathrm{cen}}_{4,n}$ for $4 \le n \le 13$; $P^{\mathrm{cen}}_{4,n} > P^{\mathrm{one}}(4n)$ for all $n \ge 14$ | Exact rational crossover $n_0(4) = 14$ ($+149/2{,}333{,}772$ at $n=13$, $-2/88{,}305$ at $n=14$ for $P^{\mathrm{one}} - P^{\mathrm{cen}}$) | `m4_p_one_gt_p_cen_4_to_13_list`, `m4_p_cen_gt_p_one_even`, `m4_p_cen_gt_p_one_odd` | `check_1_controls()` |
| **C1b**: Unique maximizer on APPT outer polytopes at $4 \le n \le 13$ (`lambda^one(4n)`) | $\mathcal{H}_{4,n} \cap \bigcap_{v \in W_{4..13}} \{W_v \ge 0\}$ | Convexity + canonical basis invariance | `check_2_exact_m4_vertices()` Batch A (`n=4..13`, `verify_canonical_against_full_n`) |
| **C1c**: Unique central maximizer at $n = 14, 15$ (plus self-contained $n = 16..24$) | $\mathcal{H}_{4,14} \cap W_{14}$, $\mathcal{H}_{4,15} \cap W_{15}$, $\mathcal{H}_{4,16} \cap W_{(4,4,1,1)}$, $\mathcal{H}_{4,17..24}$ | `odd_central_strict_max` | `check_2_exact_m4_vertices()` Batches B–E (`n=14..24`) |
| **C1d**: Controls (positive & ablation) | Inner polytope membership, 4x4 LMI PSD, dropped-weight survivors | Exact integer arithmetic | `check_1_controls()` + `check_3_ablation_controls()` |
| **C2**: Universal $n_0(m) \le (m+1)^2$ and $\limsup_{m\to\infty} n_0(m)/m^2 \le 1$ ($\forall m \ge 4$) | Quadratic head-middle-tail decomposition + $G_2, G_3, G_m \ge 0$ convexity bound | `g2_g3_head_quad_bound`, `central_quadratic_gap_identity`, `concave_beta_bound_ge_2_div_m`, `small_beta_threshold_lt_sq`, `odd_parity_residual_identity` | `check_4_universal_m_plus_1_sq()` (`m=4..40` exact Fractions) |
| **C3**: Fixed-permutation Hildebrand Schur discriminant | $b^2 \le 4ac$ and $(b+2a)^2 \le 4a G_m$ ($a = 0 \implies b = 0$) | `quad_discriminant_int`, `schur_sum_bound` | Verified directly by Lean 4 compiler (`-DwarningAsError=true`) |
