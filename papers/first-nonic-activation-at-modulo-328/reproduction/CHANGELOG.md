# Changelog

## 1.0.2 (2026-12-26)
- **Explicit Hensel definition (Must-Fix 1):** Added the exact monic quartic factorization defining $S(\sigma)$, $T_k$, $y(\sigma)$, and $q_k$ in Section 1 (matching `hensel_S_mod`).
- **Citation repair (Must-Fix 2):** Removed the unrelated Suleymanov finite-mixture citation and added Meštrović (2011, `arXiv:1111.3057`) for the Wolstenholme–Lucas–Granville congruence lineage in Section 4.
- **Theorem 1 modulus precision (Must-Fix 3):** Clarified agreement modulo $3^{25}$ for $\Delta = (y - \gamma)/27$ (equivalently modulo $3^{28}$ for $y$).
- **Wolstenholme constancy proof and evaluator scope (Must-Fix 4):** Added the complete expansion showing $v_3(B^t e_t(B)) \ge 10t \ge 30 \ge 28$ for all $t \ge 3$ and scoped Table 2 to the sliding-window evaluator `eval_yk_fast`.
- **Verifier hardening and record alignment (Must-Fix 5):** Added strict CLI parsing (exit `2` on invalid flags), conditional `Section PASS` printing, built-in `--negative` mutation controls (`M1_T28_flip`, `M2_Q3_9_flip`, `M3_m15_flip`, `NEGATIVE_CONTROL failed=3/3`), and updated `RUN_RECORD.md` with exact live PDF size and hashes.
- **Comparison occupancy checks and Frobenius remark (Recommended):** Added exact checks for $m=3,6,7,8$ mod-3 occupancies (`58/58` total), added the 3-block equidistribution note, and sharpened Open Question 3 with the explicit $Q_3(\sigma)^{3^r}$ form on $k \le 120$.
- **Metadata cleanup:** Cleaned `pdfkeywords`, added `www.transoperability.org` on Page 1, removed the own-version DOI line and `\nolinkurl`, and updated `CITATION.cff` (`type: article`, clean keywords, baseline DOIs).

## 1.0.1 (2026-12-22)
- Post-release review fix in Section 3: corrected septic (`m=7`) mod-3 occupancy from `(17, 0, 16)` to `(18, 0, 15)`.

## 1.0.0 (2026-12-20)
- Initial release opening the three-level pure-nonic window `3^28`–`3^30`.
