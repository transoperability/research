# Changelog

## 1.0.4 — January 1, 2027
- Following post-release review of v1.0.3 (`10.5281/zenodo.25743781`), qualified the finite-`epsilon` "beats" statements in the Key idea, abstract, Remark, Corollary 1, and Open Questions (Settled) so that the Goemans--Williamson pairing achieves `(5+sqrt(13))/2 + epsilon` and beats `alpha_MMT(rho)` for each `rho > (7+sqrt(13))/6` once `epsilon < alpha_MMT(rho) - (5+sqrt(13))/2` (and `epsilon < 0.2588` at `rho = 2`).
- Completed the finite-`s` piecewise guarantee `alpha_s^feas(gamma_C, gamma_P)` in Theorem 3 (bifactor), distinguishing the intermediate band `gamma_C + 2 < gamma_P <= gamma_C + 2 + 1/s`, exact finite-`s` attainment of `gamma_P + 1` once `s > 1/(gamma_P - gamma_C - 2)`, and the degenerate `gamma_P = 0` infimum `gamma_C + 2`.
- Defined `delta_cl` explicitly in Theorem 5 (avoiding collision with Alimi's `delta`) and defined `S^* := V(T^*)` in the Corollary 1 proof, replacing `pi'(P)` with `(b/4)P` and `4 pi'_unvis(F)` with `b P_unvis(F)`.
- Refined Theorem 2 (broom) item 1 to describe `2k/(k+1)` as a lower bound on the request-only augmentation coefficient matching `2 + 2/lambda` as `k, lambda -> infinity`, rather than an unqualified sharp bound.
- Added the explicit partition sentence in Theorem 1 Step 3, stated Alimi's explicit `delta = 10^-108 / 16` in Section 1.1 with a derandomized row in Table 1 and quantitative threshold `beta < 5/3 - (80/63) delta + O(delta^2)` in Open Question 1, noted harmonic-grid uniformity (`q_j = (s+1-j)/s`, `p_j = 1/s`) in Theorem 4, and extended the Corollary 1 bifactor remark to arbitrary aggregated penalty vectors `pi`.
- Noted the line-metric specialization in Open Question 2 and the `rho_k` decay question after Theorem 5; cleaned the Pinsky volume format (`23:1--17`), added the `HLi2026LMP` bibliography entry, attributed the `t09` rename to v1.0.1, updated the cover date to January 1, 2027, removed the own-version DOI from page 1 and `CITATION.cff` (moving v1.0.3 to `identifiers:`), and aligned `README.md` with the compiled PDF filename, 9-page count, and SHA-256 checksums. Verification scripts and the Lean file remain byte-identical to v1.0.3 (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.3 — December 29, 2026
- Following post-release review of v1.0.2 (`10.5281/zenodo.25740783`), clarified in Section 1.1, Table 1, and Open Question 1 that pairing Alimi (2026) with MMT Theorem 1.2 yields `4` (plus `epsilon`) at `rho = 3/2` and strictly below `4` through Alimi's derandomized `3/2 - delta` ratio; corrected Alimi's `LP Solver?` entry in Table 1 from `Yes` to `No`.
- Corrected the rounded universal lower bound `(1 - exp(-gamma_E)/2)^(-1) = 1.390298...` from `1.3904` to `1.3903` in Section 1.1, Table 1, and Open Question 2, and widened the tree-metric gap interval from `[1.3904, 2.3660]` to `[1.3902, 2.3661]` so it contains both exact endpoints.
- Added the explicit finite-`s` hypothesis `gamma_P <= gamma_C + 2 + 1/s` before the optimal scale `b_s^* >= 1` formula in Theorem 6 (bifactor).
- Updated version metadata to 1.0.3 (`CITATION.cff` with `10.5281/zenodo.25740783` under `identifiers:` as `Previous version (v1.0.2)`, `README.md`, PDF filename). Verification scripts and Lean file are unchanged (byte-identical to v1.0.2).

## 1.0.2 — December 29, 2026
- Added verified DOI and arXiv identifier for `Pinsky` (`Electron. J. Probab.` 23:1--17, 2018; `doi:10.1214/17-EJP126`; `arXiv:1611.07207`, replacing the unindexed paper-number label).
- Added Crossref DOIs for `GW1995` (`doi:10.1137/S0097539793242618`) and `Archer2011` (`doi:10.1137/090771429`).
- No theorem statements, proofs, tables, or verifier scripts changed from v1.0.1.

## 1.0.1 (December 29, 2026)

### Mathematical and Proof Repairs
- **Theorem 1 (Steiner-anchor tree charging):** Replaced the unintersected branch subtree $H_i = T_{v_i}\cup\{e_{v_i}\}$ with $H_i' = F^*\cap(T_{v_i}\cup\{e_{v_i}\})$, updated all subsequent $c(H_{i_r}')$ and $T_{v_{i_r}}\cap F^*$ bounds, and added a footnote with the unrequested side-branch counterexample ($c(H_i)=103$ vs. $C/2=3$).
- **Theorem 1 (online rule, preprocessing, monotonicity):** Stated the online accept rule $2d(Y_i,V(F_\Lambda^{\min}(X)))\le w(Y_i)$ explicitly, noted $O(|V|)$ nearest-anchor preprocessing (two tree passes, $O(1)$ per arrival) and zero-probability tie handling, and expanded the Step 2 modularity exchange using $U_1\cap U_2$ and $U_1\cup U_2$.
- **Theorem 2 (broom sharpness):** Narrowed the $\lambda=1$ sharpness hypothesis to $500 < w_1 = w_2 = w < 1000$.
- **Theorem 3 & Corollary 1 (bifactor scope, piecewise limits, finite-$s$ guarantee):** Required $\gamma_C\ge 0$, $\gamma_P>0$, noted $b^*\ge 1 \iff \gamma_P\le\gamma_C+2$, added the piecewise limit $\gamma_P+1$ for $\gamma_P>\gamma_C+2$ (noting $(0,100)$ gives unconstrained $b^*\approx 0.1051<1$) and $\gamma_C+2$ for $\gamma_P=0$, gave the finite-$s$ formula $\alpha_s(\gamma_C,\gamma_P)$, and restated Corollary 1 as $\alpha_{\mathrm{bi}}(2,1)+\varepsilon$ for $s\ge\lceil 1/(\varepsilon\sqrt{13})\rceil$. Unified penalty notation to $P_{\mathrm{unvis}}(T_0)$ and rejected set $R^*$.
- **Baseline comparison & Open Question 1:** Added Alimi (`arXiv:2612.37730v1`, December 22, 2026) deterministic $3/2$-approximation paired with MMT Theorem 1.2 ($\alpha_{\mathrm{MMT}}(3/2)=4$, best known polynomial-time guarantee; Li kept as prior history). Updated Open Question 1 and the table commentary from $1.72$ / $4.0639$ to $5/3$ / $4$. Noted Hong Li's claimed $(2-1/2147516416)$-LMP result as pending appendix verification.
- **Theorem 5 (Dickman non-monotonicity):** Added $a_4=3/4$ so $a_2=3/4 < a_3=7/9 > a_4=3/4$ is explicit alongside $a_5=37/50 < a_6=20/27$.

### Verifiers, Lean Notes, Bibliography, and Metadata
- Updated both Python and C99 verifiers to check $a_4=3/4$ and reject `--negative` arguments outside `1..4` with a usage error; initialized `ccnt[24] = {0}` in C99 to eliminate uninitialized-variable warnings under `-Werror`.
- Clarified in the manuscript and README that the companion Lean 4.35.0 file contains sixteen algebraic fragments (not full graph/algorithm formalizations) and renamed `t09_lmp_gw_beats_blauth_nagele` to `t09_lmp_gw_beats_rho_1774`.
- Corrected the Pinsky bibliography entry to *Electronic Journal of Probability* 23 (2018), paper no. 3, added the BKN journal reference (*Mathematical Programming* 216:87--109, 2026), and added Alimi (`arXiv:2612.37730v1`).
- Removed the unminted own-version DOI line from page 1 and moved the v1.0.0 DOI to `CITATION.cff` `identifiers:` as `Previous version (v1.0.0)`.
