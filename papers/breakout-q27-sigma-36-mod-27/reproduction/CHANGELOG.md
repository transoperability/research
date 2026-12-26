# Changelog

## 1.0.1 — 2026-12-25
- Corrected the Catalan expansion coefficient from unsigned `C_{m-1} 3^{3m-2} / 2^{m-1}` to the exact signed formula `(-1)^{m-1} C_{m-1} 3^{3m-3} / 2^{m-1}` modulo `M_D = 3^{109}`.
- Updated all affected results across Abstract, Section 1, Theorem 1, Table 1, Figure 1, Open Questions, and verifier: `v_3(c_{36}) = 105` (`u_{81} = 16`) exposes `Q_{81}(sigma)^{36} mod 81` (`42/48`, split `(15,14,13)`, `v_3` counts `{0:6, 1:4, 2:25, 3:7}`, `6` gaps `{74,93,97,101,115,119}`); `c_{37}` is alive (`v_3(c_{37}) = 108`, unit `1`), exposing `Q_3(sigma)^{37}` (`16/46`, split `(5,5,6)`); `c_{38} == 0`; truncations are `50/120` (`m_max=34`), `46/120` (`m_max=35`), `16/120` (`m_max=36`), `0/120` (`m_max=37`).
- Corrected `S_0 = 6` (fixing v1.0.0 typo `20 mod 3`), added complete Ferrari-type Hensel recursion and series definitions (`gamma, y, D, Q_a`, canonical representative division `T_k / 27`), and clarified boundary modulus artifacts (`T_{113} == q_{113} == 0` forced by `3^{k-1}`, `>= 112` / `>= 109` in Table 3).
- Tightened verifier `--mutate` CLI validation so `--mutate 99`, `--mutate x`, and `--bogus` exit with code `2`; added `S_0 = 6`, `T_div27_exact`, `Q_81^36`, `Q_3^37`, and `trunc_36` checks (`PASSED=84 FAILED=0`).
- Narrowed Zhao (2008) / Rosen (2013) citation scope, noted finite-computation status of Theorem 1, added `3-adic, Catalan, Hensel` keywords, standardized clickable DOI links on Page 1, and added `Acknowledgments.` period.

## 1.0.0 — 2026-12-22
- Initial release (`10.5281/zenodo.25540913`): mod-27 breakout (`35/48`), shift-27 carry classification (`17` pairs), `B_{23}` engine (`v_3(d_{23}) = 114`), `PASSED=72 FAILED=0`.
