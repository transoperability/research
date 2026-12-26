# Changelog

## Version 1.0.1 — 24 December 2026
- Verifier: added `T_div27_all_k` and `y_minus_gamma_div27_all_k` checks across `0 <= k < 120`; replaced self-referential unsigned truncation comparison with direct signed Catalan comparison against `d_direct = ((y - gamma) mod 3^111) // 27` (`m_max=34`: `50/120`, `m_max=35`: `48/120`, `m_max=36`: `0/120`); added strict CLI parsing (unknown args exit `2`); commented `EXPECTED_C_V3[37] = 999` sentinel. Dual-mode `PASSED=83 FAILED=0` (`DIFF=0`, empty stderr, stdout SHA-256 `9d2d1f566b1ae5137892749778f81d26644cf910e5c8b5306e3340460f854ee2`); `--mutate 1/2/3` all exit `1`.
- Manuscript: added explicit definitions of quartic $F(x)$, Hensel factorization, $\gamma(\sigma)$, $y(\sigma)$, $d_k$, $Q_r(\sigma)$, $a_k$, $F_{23}(x)$, $P_0^{(23)}$, $s_1^{(23)}$, and $d_{23}$; unified $c_m$ (signed) vs $\tilde{c}_m = 3|c_m|$ (unsigned bookkeeping) normalization; scoped claims to finite range $0 \le k \le 119$ and noted automatic vanishing of $T_k, q_k$ for $k \ge 112$; added Frobenius explanation in Theorem 1 proof; updated Theorem 2 and Table 1 for direct signed `d_k` comparison; added dual house URLs (`.com` and `.org`), Concept DOI `10.5281/zenodo.25543078` (previous v1.0.0: `10.5281/zenodo.25543079`), and clean `pdfkeywords`.
- Metadata: harmonized `CITATION.cff` title/subtitle, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS`.

## Version 1.0.0 — 22 December 2026
- Certified the hexatriacontic second level at $M_Y = 3^{111}$ ($M_D = 3^{108}$) on $0 \le k \le 119$ (`PASSED=81 FAILED=0`).
