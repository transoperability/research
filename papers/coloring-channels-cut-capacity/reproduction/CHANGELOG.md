# Changelog

## 1.0.1 (December 25, 2026)

- Clarified that Suite A's leftmost bound certifies the complete-bipartite proxy $\Theta(K_{r_{\mathrm{core1}}, q-r_{\mathrm{core1}}})$, not a core-one family; corrected the $q=20, k=5, t=12$ finite separation to $12 < \Theta(\mathcal{F}_{\mathrm{core1}}^{\mathrm{explicit}}) < 13 < \Theta(\mathcal{F}_{\mathrm{BBBC}}) < 14$ using the explicit residual-edge counterexample ($\mu_G(1/12) = -13/3888 < 0 < 14330/371293 = \mu_G(1/13)$).
- Added the $t$ column and verifier parameters ($d_0$, $y$) to Table 1, and updated proxy wording in verifier/Lean comments.
- Replaced the Step 3 monotonicity step in Theorem 1 with the exact $z' = \min(z, r_G)$ evaluation argument and cited monotonicity of capacity under edge addition in Theorem 2.
- Added explicit $r$ asymptotic derivation, $\delta$ choice, padding, and covering conditions in Theorem 2, plus the one-line derivation of the error term in Theorem 3.
- Corrected the BCWY citation to Section I, added bibliographic entries for Scott--Sokal (2005) and Gubarev (2018), added Theorem 8/11 scope details from `arXiv:2612.29650v1`, clarified Lean 4 formalization scope, and removed the stray duplicate DOI line under the title.
- Standardized author header URLs, clean topical PDF keywords, and `Acknowledgments.` heading.

## 1.0.0 (December 23, 2026)

Initial release resolving the intermediate-alphabet regime ($\sqrt{t} = o(q)$, $q = o(t)$) for coloring channel sequences (Yu, Ge, and Schwartz, `arXiv:2612.29650v1`, Section VI; Bariffi, Cohen, Wachter-Zeh, and Yaakobi, `arXiv:2612.27023v1`, Section I):

- Bipartite cut-deletion upper bound (Theorem 1, finite and asymptotic forms).
- Balanced bipartite block covering (BBBC) construction matching the upper bound up to $o(1)$ in the Lambert-$W$ denominator (Theorems 2 and 3), yielding the three-way effective-core hierarchy $k - 1 < \lfloor k^2/4 \rfloor < \binom{k}{2}$.
- Zero-float integer fixed-point certificates (Theorem 4): Suite A (6 finite instances, $q \in \{10^6, 10^7, 10^8\}, k \in \{4,6\}$) and Suite B ($q=20, k=5, t=12$ protein alphabet).
- Uses printed theorem numbers from `arXiv:2612.29650v1`: Theorem 7 (quasi-clique bound) and Theorem 10 (IPBD construction).
