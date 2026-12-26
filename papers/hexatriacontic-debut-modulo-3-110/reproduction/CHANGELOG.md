# Changelog

## 1.0.1 — 2026-12-25
- Corrected the Catalan expansion coefficient from unsigned `C_{m-1} 3^{3m-2} / 2^{m-1}` to the exact signed formula `(-1)^{m-1} C_{m-1} 3^{3m-3} / 2^{m-1}` modulo `M_D = 3^{107}`.
- Updated all affected results across Title, Abstract, Section 1, Theorem 2, Table 1, Figure 1, Open Questions, and verifier: `v_3(c_{36}) = 105` (unit `7 mod 9`), resolving `Q_9(sigma)^{36} mod 9` (`10/48` on `[72,119]`, exponent-residue counts `(10,0,0)`, `v_3` counts `{0:6, 1:4}`); `v_3(c_{35}) = 103` (`u_{81} = 43`), placing the twin-gap closure `Q_{81}(sigma)^{35}` (`50/50`) directly inside `M_D = 3^{107}`; frozen septuple effective moduli shifted `+1` power (`3^{26}, 3^{23}, 3^{20}, 3^{17}, 3^{14}, 3^{10}, 3^{7}`, `406/406` and octuple `456/456` preserved); truncations updated to `50/120` (`m_max=34`), `10/120` (`m_max=35`), and `0/120` (`m_max=36`).
- Added full Hensel factorization recursion (`S_0 = 6`), `gamma, y, D, Q_a`, canonical representative division `T_k / 27`, and block-lift definitions (`P_0^{(r)}, F^{(r)}`).
- Clarified boundary modulus artifact at `k = 111` (`T_{111} == q_{111} == 0` forced by `3^{k-1}`, `>= 110` / `>= 107` in Table 2).
- Tightened verifier `--mutate` CLI validation (`--mutate 99`, `--mutate x`, `--bogus` exit with code `2`) and added `S_0_exact_6`, `T_div27_exact`, and `Q_9^36` checks (`PASSED=82 FAILED=0`).
- Narrowed Zhao (2008) / Rosen (2013) citation scope, noted finite-computation status on `0 <= k <= 119`, clarified "five defect-free levels", added `Hensel lifting` keyword, added `https://www.transoperability.org/`, standardized clickable DOI links, and added `Acknowledgments.` period.

## 1.0.0 — 2026-12-22
- Initial release (`10.5281/zenodo.25541011`): `B_{23}` engine (`v_3(d_{23}) = 114`), `Q_3^{36}` (`6/48`), `Q_{81}^{35}` (`50/50`), `PASSED=76 FAILED=0`.
