# Changelog

## 1.0.2 (2026-12-24)
- **Page 1 typesetting fix:** Fixed broken `\nolinkurl` escape on the DOI line beneath the version date (`olinkurldoi:...` -> `doi:10.5281/zenodo.25540197` and `doi:10.5281/zenodo.25540196`).
- **Minor heading polish:** Punctuated `Acknowledgments.` and removed the redundant `AI Disclosure` heading above `Use of AI tools.`.
- **Verifier unchanged:** Mathematical content and `verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py` remain byte-identical to Version 1.0.1.

## 1.0.1 (2026-12-24)
- **Definitions & companion citations (§1):** Added explicit definitions of the quartic Hensel system, `S(sigma)`, `T_k`, `q_k`, `Q(sigma)`, `Q_r(sigma)`, `gamma(sigma)`, `y(sigma)`, `d(sigma)`, `u_{3^r}`, `d_{81}`, `F_B(x)`, `P_0(B)`, `S_1(B)`, `e_2(B)`, and twin repunit tower indices `k_1(m) = (3^{m+11}+1)/2 + 12395` and `k_2(m) = (3^{m+12}+1)/2 + 71444`. Added active citations to Graham–Knuth–Patashnik (1994), Rosen (2013, prime-p scope noted), and companion records (`doi:10.5281/zenodo.25542820`, `doi:10.5281/zenodo.25541867`).
- **Proofs & evaluator scope (§1, §3):** Added `\begin{proof}` blocks for Theorem 1 and Proposition 2; explicitly scoped `eval_yk_fast` as cross-checked against the direct series at `k in {74, 97, 119}` only.
- **Verifier CLI & checks:** Added `T_div27_all_k`, `54q_eq_T_all_k`, `Q243_q2_to_q8_mod243`, `Q243_q9plus_vanish`, `Q9_27_items`, `Q27_27_term_count`, and `Q27_26_support_and_gaps`, plus strict CLI parsing supporting `--mutate {1|2|3}` (`--negative` alias for `--mutate 1`; unknown arguments exit `2`).
- **Open Questions & coefficients (§2):** Replaced the misstated Q1 with the lifted `Q_{27}(sigma)^{27} mod 27` (17 terms) question, incorporated the `Q_{27}(sigma)^{26} mod 27` partial closure (53/55, gaps `{81, 85}`), added `Q_{243}` coefficients `(91, 47, 47, 132, 135, 162, 162)` and `k >= 9` truncation justification, clarified `u_{27}, u_9, u_3` and the `gamma^{-53}` factor.
- **Metadata & house hygiene:** Updated header to `Version 1.0.1 · December 24, 2026`, added `https://www.transoperability.org/`, Concept DOI `10.5281/zenodo.25540196`, prior v1.0.0 `10.5281/zenodo.25540197`, topical `pdfkeywords`, and `CITATION.cff` keywords. Note for registry metadata sync: live v1.0.0 Zenodo metadata title contained typo `Heptacisic` (should be `Heptacosic`) and missing caret in `Q243(σ)^(25)`.

## 1.0.0
- Initial release (`doi:10.5281/zenodo.25540197`).
