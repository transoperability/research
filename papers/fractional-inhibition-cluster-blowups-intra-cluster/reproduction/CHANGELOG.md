# Changelog

## 1.0.4 (2026-12-22)
- Released as 1.0.4: version 1.0.3 was already published (10.5281/zenodo.25527381); this is candidate 1.0.3-rc2 under the next version number.
- Following post-release review, corrected the $\Delta_3 > 0$ characterization in the Abstract and Theorem 2(i) from $(\gamma^*, 1/\beta)$ to $(\rho_-, \rho_0) \cup (\gamma^*, \infty)$, noting that on $(0, 1/\beta)$ positivity holds precisely on $(\gamma^*, 1/\beta)$, and updated the rounded upper endpoints of $\Delta_5 < 0$ to $0.637676\dots$ ($M_1, M_2$) and $0.982796\dots$ ($M_3$).
- Corrected the concept record DOI to `10.5281/zenodo.25309392` in the manuscript header and `README.md`, updated previous-version metadata to `10.5281/zenodo.25499535` (version 1.0.2), set the new version DOI placeholder to `10.5281/zenodo.25554684`, and fixed the title of reference [1] (`10.5281/zenodo.24978814`) to *Stable full-support equilibria in three six-vertex nonclique networks*.
- Replaced the basis in the proof of Theorem 1 with the cluster indicator basis $\{\mathbf{1}_{S_j}\} \cup \{e_c - e_{j_0}\}$, yielding exact block-diagonalization with blocks $zI_n + C^{(\mathbf{r},\boldsymbol{\gamma})}(\beta) + t\,\mathbf{1}\mathbf{r}^\top$ and $z + 1 - \beta\gamma_j$.
- Added the exact polynomial and Sturm proof of Theorem 2 and the explicit rational formulas for $y = C^{-1}\mathbf{1}$ (with $D = u^5+7u^4+20u^3+31u^2+28u+13$ and $u_{\mathrm{ceil}}+1$ solving $s^3 - s - 1 = 0$) in the proof of Theorem 3; clarified in Abstract and Section 4 that `evidence/verify.py` certifies point witnesses complementing those proofs.
- `evidence/verify.py` and `evidence/witnesses.json` are unchanged from version 1.0.2.

## 1.0.2 (2026-12-22)
- Following post-release review, corrected the $\Delta_5 < 0$ domain bound in the Abstract and Theorem 2(i) from $\gamma_2 \le 1/2$ to $-699 \le \gamma_2 \le 1/2$, noting that $\Delta_5$ is positive for $\gamma_2 < -699.114\dots$ where $c_2 < 0$ (non-Hurwitz reduced spectrum), with root intervals $(-699.1146\dots, 0.6377\dots)$ for $M_1, M_2$ and $(-699.1148\dots, 0.9828\dots)$ for $M_3$.
- Updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and PDF previous-version metadata to cite `10.5281/zenodo.25395457` (version 1.0.1).
- `evidence/verify.py` and `evidence/witnesses.json` are unchanged from version 1.0.1.

## 1.0.1 (2026-12-17)
- Scoped Theorem 2(i) and Abstract to the exact $\Delta_3 > 0$ threshold interval $(\gamma^*, 1/\beta)$ with $\gamma^* = 0.355602\dots$ ($M_1, M_2$) and $0.480206\dots$ ($M_3$).
- Restricted Theorem 3(i) and Abstract $u_{\mathrm{ceil}}$-invariance to $\gamma_0 > -1/(2+u_{\mathrm{ceil}}) = -0.4301597\dots$, and stated the singular-boundary ceiling $u_{\mathrm{sing}}(\gamma_0) = -1/\gamma_0 - 2$ below that threshold.
- Corrected the Sherman--Morrison denominator condition in the proof of Theorem 3 and the marginal-eigenvalue phrasing at $\gamma_j = 1/\beta$ in Abstract and Theorem 1(iii).
- Added Section 5 (`Open questions`), previous-version DOI line (`10.5281/zenodo.25309393`), and accurate 3-pass `pdflatex` engine record in `RUN_RECORD.md`.

## 1.0.0 (2026-12-16)
- Relaxed binary cluster types ($\gamma_j \in \{0, 1\}$) to arbitrary real intra-cluster inhibition weights $\gamma_j \in \mathbb{R}$.
- Proved exact $R \times R \to n \times n$ spectral factorization and sharp intra-cluster threshold $\gamma_j < 1/(2+u)$.
- Established split-spectrum obstruction at $j = 2$ across $M_1, M_2, M_3$: $\Delta_3 > 0$ restoration inside $\gamma_2 \in (0, 1/2)$ with persistent $\Delta_5 < 0$, vs.\ full reduced Hurwitz stability at $\gamma_2 = 2/3$ violating intra-cluster stability.
- Proved $u_{\mathrm{pos}}$-ceiling invariance and open stability window $\gamma_0 \in (-1/(\beta(r_0-1)), 1/\beta)$ at source site $(M_2, 0)$.
- Pre-release hygiene update: standardized page 1 author block (`Henry Chan Jung / B2AGI · TRANSOPERABILITY / transoperability.com · .org / ORCID 0009-0007-6512-3326`), added an `Acknowledgments.` section, and replaced the file-writing call in `evidence/verify.py` with a read-only comparison against the shipped `evidence/witnesses.json`.
