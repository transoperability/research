# Changelog

## Version 1.0.2 — 2026-12-25
- Adjusted wording in Acknowledgments to use neutral reader-facing phrasing (`anonymous reviewers`).
- Updated package metadata (`CITATION.cff`, `README.md`, and manuscript date) to `1.0.2` and refreshed `SHA256SUMS`.
- No mathematical definitions, theorems, proofs, tables, or verification scripts changed relative to `1.0.1`.

## Version 1.0.1 — 2026-12-25
Revision addressing post-release review of v1.0.0 (`doi:10.5281/zenodo.25617475`):
- **Prior-art attribution (Section 1, Table 1, bibliography)**: Corrected Abel et al. (`arXiv:2502.08898v2`) authors, title (*Learning in Strategic Queuing Systems with Small Buffers*), and conclusion section (Section 5); clarified that Foster & Tardos Theorem 4.9 and Abel et al. Theorem 3 are uniform-random single-queue constructions (not server tie-breaking statements).
- **Counterfactual convention (Section 2)**: Stated explicitly that the multi-queue upper bound (Theorem 3.1) uses Foster & Tardos Lemma 4.3's convention ($u_t(j)=1$ whenever $Q_j(t)<K$), while the lower-bound construction (Theorem 3.2) holds even under adversarial tie-breaking.
- **Multi-queue lower-bound precision (Abstract, Section 2, Theorem 3.2)**: Defined $\alpha = (\sum_j \mu_j)/(\sum_i \lambda_i)$; renamed common per-server rate to $\bar{\mu} = \lambda_{\max}-\eta$ to avoid collision with total $\mu = \sum_j \mu_j$; tightened the sufficient condition to $\bar{\mu}/m + K/E < \eta/2$; replaced exact $f$ equalities with rational rounding intervals.
- **Sandwich proof algebra (Theorem 4.1)**: Inserted the explicit lower-bound equivalence ($x_-^{K+1} > \lambda^{K+1}$) and upper-bound equivalence ($2\lambda\delta \ge (1-\lambda)x_+^{K+1}$ with $(1+2\delta)^{K+1} \le e^{1/2} < 2$).
- **Stationary chain & uniqueness (Theorem 4.1)**: Distinguished the top-step ratio $p_j(1-\mu_j)/\mu_j$ at $K-1 \to K$ from $r_j$ below $K$; added the continuity/monotonicity proof of uniqueness of $\mathbf{p}^* \in \Delta^{m-1}$ with $p_j^* > 0$.
- **Lean 4 scope alignment (Section 5, `README.md`, Lean header comment)**: Aligned all descriptions to the exact list (`thm01`–`thm04` arithmetic shells, `thm05`–`thm08` birth–death algebra, `thm09` Bernoulli bound, `thm10a` rational-root hypothesis, `thm10b` conditional inequality, `thm11` separation arithmetic, `thm12` witnesses; not executed locally due to absent Lean CLI).
- **Table, Remark, Acknowledgments, README, and metadata**: Added `>=`/`(sup)` qualifiers and $1+\Theta(2^{-K})\to 1$ to Table 1; added saturated condition to the Hamacher-floor Remark; updated Acknowledgments to distinguish anonymous pre-release checks from v1.0.0 post-release review; added negative-control reproduction commands to `README.md`; added `https://www.transoperability.org/` to Page 1 author block and cleaned `pdfkeywords`; updated `CITATION.cff` to `1.0.1`.

## Version 1.0.0
- Initial release addressing finite-buffer overprovisioning in strategic queuing with no-regret learners (following Foster & Tardos, arXiv:2610.19179v1, and Abel et al., arXiv:2502.08898v2).
- Renamed buffer capacity from B to K to avoid collision with the minimum busy-step count B in Foster & Tardos (p. 12).
- Defined F_j once as pre-acceptance full steps (Q_j(t) = K) and counted busy steps B_j in the upper bound as in Foster & Tardos (p. 12).
- Corrected the stationary single-queue exponential upper bound by adding the missing condition lambda^(K+1) < 1/2 (explicitly recording the counterexample at K=1, lambda=9/10 where alpha_1^stat = 10 > 1.18).
- Included own-server epochs (+mu/m) in the multi-queue rotating-epoch regret bound (tightened to +bar{mu}/m and < eta/2 in v1.0.1).
- Updated Table 1 at K=1 to 2 (attributed accurately in v1.0.1 to the uniform-random single-queue constructions of Abel et al. Theorem 3 and Foster & Tardos Theorem 4.9).
- Scoped general (non-stationary) single-queue overprovisioning for K >= 2 as open between alpha_K^stat(lambda) and 1/(1-lambda).
- Documented actual scope of bundled Lean 4 source file (not executed locally; CLI absent).
