# Changelog

## 1.0.0 (2026-12-26)

- Initial release candidate completing the sharp bound $\lambda_1^G(S^{n-1}) \le 4(n+2)$ across all symmetric ($S_d$), alternating ($A_d$, unique exception $A_5$ on $\mathbb{R}^3$ with $\lambda_1 = 42$), and classical Weyl groups ($B_d$, $D_d$), building on the involution-quartic method of Mendes and Tran (`arXiv:2612.39568v1`).
- Includes all-$d$ sharpness proofs for $S_d$ ($d \ge 4$), $A_d$ ($d \ge 6$), $B_d$ ($d \ge 3$), and $D_d$ ($d \ge 3$), plus the single-orbit spherical design upper bound corollary (at most $7$-designs outside the $A_5$ exception; at most $11$ for $A_5$).
- Packages `scripts/independent_check.py` (exact verifier of record), `lean/ArithmeticLemmas.lean` (integer identities and inequalities only, renamed from the source bundle), `README.md`, `CITATION.cff`, `RUN_RECORD.md`, and `SHA256SUMS`.
