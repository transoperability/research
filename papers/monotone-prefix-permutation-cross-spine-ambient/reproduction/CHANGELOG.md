# Changelog

## Version 1.0.0 (2026-12-16)
- Introduced prefix-permutation optimization $M_\pi^{\mathrm{perm}}(k) = \min_{\sigma \in S_k} M_{\sigma(\pi_{\le k})}^{\mathrm{cross}}(k)$ over cross-spine ambient absorption.
- Proved monotonicity in $k$, soundness ($b_w(G) \le c_r + \tau_{\mathrm{perm}}^*$), and the six-level pointwise dominance chain ($M_\pi^{\mathrm{perm}} \le M_\pi^{\mathrm{cross}} \le M_\pi^{\mathrm{pipe}} \le M_\pi^{\mathrm{hyb}} \le M_\pi^{\mathrm{tree}} \le H_\pi$).
- Verified three pure-integer witnesses ($G_1$--$G_3$) including simultaneous six-level strict separation $(0 < 1 < 3 < 4 < 5 < 8)$ at $k=4$ (`DIFF=0`, 3/3 checks passed).
