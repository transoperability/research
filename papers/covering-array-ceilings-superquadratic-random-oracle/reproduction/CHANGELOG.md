# Changelog

## 1.0.1 (2026-12-31)
Post-release review revision addressing all mathematical, citation, and verification-scope findings:
- **Theorem 2 (Covering-Array Relaxation Ceiling):** Replaced the erroneous binomial lower bound with the Katona--Kleitman--Spencer strength-$2$ covering-array bound ($k \le \binom{N-1}{\lceil N/2\rceil}$, $M \ge 2^{t-2}N$ for $k = m-t+2$) and added the complete proof covering both the exhaustive finite part and the analytic tail with per-$(t,M)$ $\varepsilon$-bounds.
- **Verification suite (`T2b`):** Added exhaustive finite scan plus analytic tail check (`T2B_CEILINGS=PASS bal_max=2.4904e-05 unopt_max=1.0233e-06`) and updated the documentation and Table 1 caption to distinguish exact rational checks from float checks with relative slack $\ge 3\times 10^{-3}$.
- **Model bridge (Eq. (1)):** Explicitly defined $Q_{\mathrm{adv}}$ in both regimes and bounded the ceiling approximation error in $n$.
- **Theorem 1:** Clarified the reciprocal scaling of $v_{y,i}$, defined $E = r\mu_m$, and stated $\mu_m > 2$ for $m \ge 5$ (noting $\mu_5 = 835/372$).
- **Theorem 3:** Added complete proof of the Rao-bound impossibility chain for all $\ell \ge 6$, $m \ge \ell$.
- **Theorem 4:** Added complete proof of the Chernoff union-bound certification chain and removed the unverified baseline ratio reference.
- **Theorem 5:** Replaced with explicit feasible dual solutions for $\mathrm{AND}_6 = 1517/630$ and $\mathrm{ALL\text{-}EQUAL}_6 = 1507/310$ with proof, removing the unverified $C_8 = 58/7$ and $14.527$ claims.
- **References and house formatting:** Added citations to Rao (1947), Katona (1973), and Kleitman--Spencer (1973); updated the Aaronson--Ambainis status note and Open Question 1 quotation ellipsis; standardized cover metadata and author signature.

## 1.0.0 (2026-12-30)
Initial release.
