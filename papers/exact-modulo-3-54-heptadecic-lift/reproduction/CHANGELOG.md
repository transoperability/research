# Changelog

## 1.0.1 — 2026-12-24
- Added self-contained §1 definitions of the formal variable $\sigma$, quartic factorization $(X^2 - P X + R)(X^2 + p_0 X + r_0) = X^4 + c_3 X^3 + c_2 X^2 + c_1 X + c_0$ with explicit $c_0,\dots,c_3$, $\rho^2 = R$, $S(\sigma)$, $A_k = T_k = 3^{k-1} S_k/2$, $y(\sigma)$, $Q(\sigma)$, $u_3/u_9/u_{27}$, $Q_3/Q_9$, and moduli $M_Y, M_D, M_{\mathrm{chk}}$ (Table 1).
- Removed the false parenthetical `"(independent of k)"` in both the Abstract and §2; stated that $q_k = ((T_k/27)\cdot 2^{-1})\bmod 3^{51}$ is well defined since $T_k \equiv 0 \pmod{27}$ and takes 54 distinct values on $0 \le k < 120$ (53 nonzero on $2 \le k \le 54$).
- Corrected the truncation proof in Theorem 1 ($m = 18$ uses $v_3(c_{18}) = 51 + v_3(C_{17}) = 52$; stated $3$-integrality of $Q$ and $\gamma^{1-2m}$) and explicitly disclosed that the $0/120$ agreement is an implementation cross-check of the binomial identity from shared coefficients $A_k = 54 q_k$.
- Upgraded `verification/verify_mod58149737003040059690390169_heptadecic.py` from 76 to 82 checks (adding quartic factorization, $\rho^2 = R$, and exact-divisibility gates before every floor division) and added `--mutate {1,2,3}` / `--negative [{1,2,3}]` CLI negative controls (exit `1`) and invalid-argument handling (exit `2`).
- Clarified fast-evaluator cross-check scope ($k \in \{70,85,119\}$), fixed-offset constants $k_1, k_2$, lookback width `max_shift = 68`, Table 3 column headers, and exact $m = 41$ coincidence wording (`modulo 3^{54} with common value exactly 3^{53}`).
- Corrected attributions: Wolstenholme/Rosen (2013) as multiple-harmonic-sum framework with Morita-gamma shifted product; Kummer / Alter–Kubota (1973) / Deutsch–Sagan (2006) alongside Stanley (1999) for Catalan valuations.
- Standardized author block with both `https://www.transoperability.com/` and `https://www.transoperability.org/`, added Version `1.0.1` to `\date`, cleaned `pdfkeywords`, structured 4-part Open Questions, and added a note flagging the v1.0.0 Zenodo metadata subtitle mismatch (`Q9(sigma)^(17)` and `B = 3^9`).
- Reconciled `RUN_RECORD.md`, `README.md`, and `CITATION.cff` with the exact built PDF byte count (354,957 B), SHA-256 hashes, and verifier runtime.

## 1.0.0 — 2026-12-20
- Initial exact modulo $3^{54} = 58{,}149{,}737{,}003{,}040{,}059{,}690{,}390{,}169$ heptadecic lift of $y(\sigma)$, opening the two-level pure-heptadecic window $3^{54}$--$3^{55}$.
- Note (retroactive erratum recorded in 1.0.1): v1.0.0 `paper/main.tex` listed only `www.transoperability.com`, and the deposited v1.0.0 PDF was 86,791 bytes (not 315,647 bytes).
