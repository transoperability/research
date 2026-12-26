# Changelog

## 1.0.1 (2026-12-24)
- **Definitions & scope (§1):** Added explicit definitions of the quartic factorization system, `Q_r`, `u_{3^r}`, `F_B(x)`, `P_0`, `S_1`, `e_2`, twin repunit index formulas `k_1(m) = (3^{m+11}+1)/2 + 12395` and `k_2(m) = (3^{m+12}+1)/2 + 71444`, Rosen (2013) scope clarification, and citation to the companion next-level result (`doi:10.5281/zenodo.25542999`).
- **Proof fix (§3):** Corrected the parenthetical explanation of the degree-5 lift: `\sigma^5 Q_3(\sigma)^{20}` is not confined off `3\mathbb{Z}` (it carries coefficient `1` at `\sigma^{45}`, contributing `18\sigma^{45}`), and the strict three-tier bipartite separation in `Q_{27}(\sigma)^{21} \bmod 27` arises via cancellation across the full multinomial expansion (net coefficient `26` at `\sigma^{45}`).
- **Evaluator & tower scope (§4):** Renamed §4 heading to `Modulo 3^{67}`, narrowed `B = 3^{14}` shifted-factorial evaluator claims strictly to `k \in {70, 85, 119}` checked against the direct series, and removed the unverified `2 \cdot 3^{70} \bmod 3^{72}` ceiling claim.
- **Theorem prerequisites & verifier:** Added explicit Theorem 1 prerequisites (`27 \mid T_k`, `54 q_k \equiv T_k \pmod{3^{67}}`, `27 \mid (y_k - \gamma_k)`), automatic vanishing note for `k \ge 68`, and corresponding checks in `verification/verify_mod92709463147897837085761925410587_henicosic.py` plus `--skip-b`, `--mutate {1|2|3}`, and unknown-argument exit code `2`.
- **House hygiene & figure:** Removed unused `knuth1997`/`stanley1999` references, updated `pdfkeywords`/`CITATION.cff` keywords, added `https://www.transoperability.org/`, adopted 4-part Open Questions, and made `paper/generate_fig.py` path-portable.

## 1.0.0
- Initial release (`doi:10.5281/zenodo.25543221`).
