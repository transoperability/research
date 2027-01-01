# Changelog

## 1.0.0 (2027-01-01)
- Post-release review correction: replaced the definition of $R_j(t)$ with the exact rational function $R_j(t) = \prod_{0 \le \ell,\, 4\ell < 2j+1} (1 - ((2j+1-4\ell)/4)^2 t)^{-2}$ having positive Taylor coefficients, and updated the Abstract, Key idea, Worked example ($j=1$), One-reason summary, and `README.md` accordingly (removing every polynomial description of $R_j$).
- Post-release review correction: replaced the proof of Theorem 1 with the complete Euler beta integral, quadratic and Euler hypergeometric transformations, and Watson's lemma proof matching every term of the finite-sum residue formula with the rising-factorial comparison and Bernoulli difference identity.
- Post-release review correction: upgraded Theorem 4 to an all-$j$ proof that $L_s(j) > 0$ for $1 \le s \le 4j$ and hence $\rho_{m,j} > 0$ for all $j \le m \le 5j$ via the Dirichlet beta bound on $|E_{2s}|$, log-convexity, and Stirling's upper bound; removed the superseded two-regime ratio note and the Section 5 "Decisive step" paragraph; updated the Abstract, Proof scope, Section 4 heading, Table 2, and Section 5 item (2).
- Minor Section 1 citation corrections to reference Section 4, Corollary 3.6, and Section 5 of Miana, Newton, and Romero (2026).
- Retains the standardized `\paragraph{Use of AI tools.}` disclosure immediately before References, unread-candidate scope separation for `aiXiv:2612.13829`, and exact pure-integer verification (`ALL_CHECKS_PASS`).
- Refreshed PDF/TEX sizes, SHA-256 hashes, and root-relative `SHA256SUMS`.
