# Changelog

## 1.0.1 (2026-12-25)
- Corrected the Zhao (2008) DOI in the bibliography to `10.1142/S1793042108001146` and narrowed Wolstenholme-type references to classical `p >= 5`, noting Legendre's formula for Catalan `3`-adic valuations.
- Replaced the invalid `(Q_9^3 + 9R)^9` argument in Section 2 with the exact Frobenius proof `A^3 = C + 3D => A^27 = (C + 3D)^9 === C^9 (mod 27)` for the `3Z`-rigidity of `Q_27(sigma)^27 mod 27`.
- Added explicit definitions in Section 1 for the monic quartic Hensel system `S(sigma)`, `T_k`, `q_k`, `Q(sigma)`, `Q_N(sigma)`, `gamma(sigma)`, `y(sigma)`, `d(sigma)`, and clarified `M_prev = 3^83`.
- Added explicit definitions for `P_0(B)`, `S_1(B)`, `e_2(B)`, truncation degree bound `d = floor(89/r_start) + 1`, and scoped the `B_17` claim at `3^85` to the quadratic correction.
- Qualified `T_85 = q_85 = 0` in Table 1 as forced by the `3^(k-1)` factor (`v_3(S_85) = 0`), contrasting with genuine `T_82 = q_82 = 0` (`v_3(S_82) = 3`).
- Added strict CLI flags (`--mutate {1,2,3}`, `--negative`, invalid args exit 2) and extended assertions (`passed=112 failed=0`), including `T_div_27_all_k_2_to_119`, truncation valuation distributions, `Q_9^27`, `c_25/c_26` units, and the `Q_81^27 mod 81` preview (`43/55`, 12 remaining gaps).
- Updated Open Questions 1 and 3 to incorporate the `Q_81^27` preview and scope the `u_m` alternation to `m <= 71`.
- Normalized author metadata (`https://www.transoperability.com/` and `https://www.transoperability.org/`), `pdftitle`/`pdfkeywords`, and clean 3-pass `pdflatex` compilation (0 warnings, 0 overfull/underfull).

## 1.0.0 (2026-12-21)
- Initial release establishing the third heptacosic expansion modulo `3^84` (`M_D = 3^81`).
- Lifted `Q_27(sigma)^27 mod 27` (`17/55` on the `3Z` sublattice, split `(17,0,0)`).
- Achieved complete `56/56` full support of `Q_81(sigma)^26 mod 81` on `[52,107]`, closing `{81,85}` at `54 = 2*3^3`.
- Confirmed `3^84` as the last zero-defect modulus for `B = 3^17` (`defect mod 3^85 = defect mod 3^86 = 2*3^84`).
- Extended base block `m = 122` (`d_83 = (2, 2, 2)`) and twin repunit tower through `m = 72` modulo `3^84`.
