# Changelog

## Version 1.0.1 — 24 December 2026
- Self-contained revision of Version 1.0.0 (`10.5281/zenodo.25542820`) under Concept DOI (`10.5281/zenodo.25542819`).
- Added Table 1 with exact definitions of `S(sigma)`, `T_k`, `q_k`, `Q(sigma)`, `Q_r(sigma)`, `gamma`, `y`, `d_k`, `c_m`, `v_3`, `u_{3^t}`, `F_B`, `P_0`, `S_1`, `e_2`, base block indexing, and tower indices `k_1(m), k_2(m)` and `u_h`.
- Distinguished classical references (Granville 1997, Rosen 2013, Koblitz 1984) from the internal series and tower specifications.
- Extended both Table 2 and the standalone verifier to cover all seven twin repunit tower rows `57 <= m <= 63` (certifying all six levels `h = 70..75` of the alternating coincidence `u_h = 1, 2, 1, 2, 1, 2` plus `m = 63` vanishing).
- Added `T_div27_all_k` and block-engine defect checks for `r = 14, 15` (confirming `v_3 = 5r - 1`, leading digit `2` across `r = 14, 15, 16`), built-in mutations (`--mutate 1, 2, 3`, exit `1`), and unknown-argument rejection (exit `2`), raising exact checks from `78` to `95` (`passed=95 failed=0`).
- Clarified `"First"` in the title/abstract as the initial level of the tetracosic window, refined Figure 1 and Table 1 captions, cleaned PDF keywords, and rewrote Open Questions in four-part form (`Settled`, `Open`, `Decisive step`, `Start here`).

## Version 1.0.0 — 21 December 2026
- Determined the first tetracosic level (`m = 24`) modulo `3^75` (`M_D = 3^72`) on `0 <= k < 120`.
- Certified Frobenius compression `Q_3(sigma)^24 = Q_3(sigma^3)^8 mod 3` (`13/49` support, `36` gaps), symmetric tricosic defects `(16, 16, 16)`, and block engine `B = 3^16` (`v_3 = 79`).
