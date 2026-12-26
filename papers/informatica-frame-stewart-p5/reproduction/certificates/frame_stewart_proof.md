# Proof Certificate — Quotient Soundness & Bidirectional Optimality (`FRAME_STEWART_P5`)

1. **Symmetry Quotient Reduction ($S_{p-2}$ Automorphism):**
   In any state $s : \{0,\dots,n-1\} \to \{0,\dots,p-1\}$, permuting the intermediate pegs $\{1,\dots,p-2\}$ via any bijection $\sigma$ fixing `0` (`start`) and `p-1` (`goal`) preserves top-of-stack blocking (`hasSmallerOnPeg_set_eq`, `perm_preserves_legal_step`) and hence preserves every valid $k$-step path (`perm_preserves_valid_path`). Since `start` and `goal` are fixed points of $\sigma$, quotient shortest-path distances equal full-graph shortest-path distances identically.
2. **Bidirectional Disjoint-Balls Lower Bound:**
   For any symmetric graph (`legalMove_symm`), if the explored forward $d_f$-ball $B_f(d_f)$ and backward $d_b$-ball $B_b(d_b)$ have empty intersection prior to distance $d_f + d_b + 1$, then any valid path of length $L \le d_f + d_b$ would split at $k = \min(L, d_f)$ into a state $w \in B_f(d_f) \cap B_b(d_b)$, a contradiction (`bidirectional_disjoint_balls_lb`).
3. **Constructive Upper-Bound Replay:**
   All 28 concrete unquotiented shortest paths `(0,...,0) -> (p-1,...,p-1)` (`p=5,6`, `n=1..14`) have been replayed step-by-step from [witnesses/hanoi_quotient_certs.json](witnesses/hanoi_quotient_certs.json) by [verification/verify_frame_stewart.py](verification/verify_frame_stewart.py) matching `fs_p5_table_1_to_15` and `fs_p6_table_1_to_14`.
