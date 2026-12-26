# Mapping: `SeqReconRefutation.lean` <-> `VITA_DNA_SEQ_RECON` Combinatorial Bounds

STATUS: COMPLETE

- **Target Model (`arXiv:2509.24237v1`, §II & §V):** $q$-ary deletion ball intersection $N_q(n, 2, t) = \max_{d_L(\mathbf{x},\mathbf{y}) \ge 2} |D_t(\mathbf{x}) \cap D_t(\mathbf{y})|$, where $d_L(\mathbf{x},\mathbf{y}) = n - |\mathrm{LCS}(\mathbf{x},\mathbf{y})| \ge 2 \iff D_1(\mathbf{x}) \cap D_1(\mathbf{y}) = \emptyset$.
- **Lean 4 <-> Algebraic Correspondence (`proof_files/SeqReconRefutation.lean`, Lean 4.35.0 Init-only, zero `sorryAx`):**
  - `double_swap_beats_prefix_iff` & `boundary_witness_t6_n12` / `boundary_witness_t8_n17` <-> numerator inequality after clearing positive denominators in $4\binom{n-4}{t-2} > 6\binom{n-5}{t-2}$ characterizing when double-transposition $M_0^{(q)}$ leading term exceeds prefix-only $M_1^{(q)}$ ($n < 3t - 2$).
  - `conj1_deficit_t4_pos`, `conj1_deficit_t5_linear`, `conj1_deficit_t6_quadratic` <-> proved strictly positive / strictly growing polynomial gaps `2` ($t=4$), `2n - 13` ($t=5, n \ge 7$), and `(n-7)^2` ($t=6, n \ge 8$) established between `M1_3210` ($\mathbf{w}^{\mathrm{rev}}$) and Wang–Li–Fu's Conjecture 1 pair ($\mathbf{w}_{\mathrm{conj}}$).
  - `t3_linear_growth` <-> positivity and $+6$ step growth of $6n - 22$ matching exact $N_4(n, 2, 3)$ across $n = 5..8$.
- **Scope Separation:** Lean proves the cleared integer inequalities and polynomial gap identities (`C1 FORMALIZED`); exact subsequence-ball enumeration (`q=3` controls, `q=4` exhaustive search `n=5..7`, and explicit witness comparisons across $q=4$ `n=6..15` and $q=5$ `n=10,12`) is verified independently by `verification/verify_vita_seq_recon_v1.py` (`C2 WITNESS_VERIFIED`).
