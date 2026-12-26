# Changelog

## 1.0.4 (2026-12-26)

- Post-release review revision of v1.0.3 (`10.5281/zenodo.25628579`, Concept DOI `10.5281/zenodo.25586914`):
  1. **Must-Fix 1:** Removed organizational labels (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `paper/main.tex` `pdfkeywords`, added `https://www.transoperability.org/` alongside `.com` in the page-1 author header, removed the own-version DOI line from page 1 (updating previous-version pointer to v1.0.3 `10.5281/zenodo.25628579`), and separated deposited v1.0.3 PDF facts from historical and v1.0.4 candidate build facts in `RUN_RECORD.md`.
  2. **Must-Fix 2:** Explicitly defined the common support interval `$b := \min_i \essinf X_i$`, `$a+b := \max_i \esssup X_i$`, and handled the trivial `$a = 0$` case in Theorem 1 `(3) => (4)` before dividing by `$a$`.
  3. **Recommended 1:** Separated Concept DOI and previous-version archive lines cleanly at the end of `README.md`.
  4. **Recommended 2:** Added explicit machine slope-sign checks (`A_s1_slope`, `A_s2_slope`) in `scripts/check_independent_epistemic_mdp.py` (`checks=64` -> `checks=74`).

## 1.0.3 (2026-12-25)

- Post-release review revision of v1.0.2 (`10.5281/zenodo.25618108`, Concept DOI `10.5281/zenodo.25586914`):
  1. **Must-Fix 1:** Corrected `README.md` previous-version metadata (pointing to v1.0.2 `10.5281/zenodo.25618108`), updated `CITATION.cff` to `1.0.3` (`2026-12-25`), removed organizational labels from `main.tex` `pdfkeywords`, and added `https://www.transoperability.org/` to the page-1 author header alongside `.com`.
  2. **Must-Fix 2:** Replaced "continuity" with "upper semicontinuity" (infimum over compact `P` of jointly continuous functions) in the attainment step of Theorem 3(1).
  3. **Recommended 1–4:** Added the mixed initial-distribution upper bound (`<= 1`) and explicit absence of uniform optimality for `P_hedge` in Theorem 3(2); spelled out the affine rescaling and reward scaling of Figure 3 in Theorem 1 `(3) => (4)`; defined `M_c`, policy classes `Pi_H`, `Pi_M`, `Pi_S`, `Pi_SD`, and `V^{pi,tilde P}` in Preliminaries; added the coupling proof of 1-Lipschitz continuity for `g` (Step 1) and the subsequence note for `u_m -> 0` (Step 3, `c=0`).
  4. **Verification Record:** Refreshed `RUN_RECORD.md` with exact v1.0.3 build facts and SHA-256 hashes (marking prior candidate records as historical).

## 1.0.2 (2026-12-25)

- Post-release review revision addressing two required items, three recommended items, and optional metadata polish:
  1. **Must-Fix 1 (CRITICAL):** Replaced the Lemma 4.8(i) attribution in Theorem 1's `(3) => (4)` and `(2) => (4)` proofs with the exact `gamma_n = e^{-1/n^2}` limit argument citing eq. (13) in the proof of Lemma 4.8 (Figure 3) of Benyamine et al. (2026). Added a remark on deterministic necessity.
  2. **Must-Fix 2:** Rewrote the component-wise `s`-rectangularity failure proof in Theorem 3(2) using closedness of partition components under Definition B.2, and added the one-state marginal product note for trajectory-wise `s`-rectangularity (Definition B.3).
  3. **Recommended 1–3:** Unified "satisfying either one-sided continuity" in the Abstract and Introduction; added the DP Theorem 4.4 contrast sentence; filled four small proof details (`g` nondecreasing via range dependence, `q(t) in [0,t]`, induction condition for `Delta(2^k u_m)`, frontier attainment and nonempty `S_C` footnote); sharpened the Proposition 3.7 contrast remark, split Definition 4.5 from Notation p. 2, noted equivalence of `rho(0)=0` + translation invariance with `rho(d)=d`, and spelled out Theorem 2's `a fortiori` logic.
  4. **Metadata:** Added Concept DOI `10.5281/zenodo.25586914` and previous version v1.0.1 (`10.5281/zenodo.25609922`), topical `pdfkeywords`, and Version 1.0.2 (December 25, 2026).

## 1.0.0-rc1 (2026-12-24)
- Initial release candidate characterizing monetary (translation-invariant) risk measures $\rho : L^\infty_c \to \mathbb{R}$ without continuity hypotheses in the ambiguity-averse MDP model of Benyamine et al. (`arXiv:2612.31397v1`, NeurIPS 2026), together with the elementary Uncertain-Frontier-into-Nominal-Core robust MDP class ($\mathcal{P}_{\mathrm{hedge}}$).
- Uses a domain-safe proof of range dependence strictly inside $L^\infty_c$ (scaled-Beta approximations and $g(t) := \rho(\operatorname{Unif}[0,t])$, avoiding two-point laws) and witnesses discontinuity of $\rho_c$ inside $L^\infty_c$ via $X_n = -K(1-nU)^+$ and $Y_n = K(1-nU)^+$ ($K > c$).
- Credits `arXiv:2612.31397v1` (Lemma 4.8, Theorem 4.9, Corollary 4.10, Lemma C.1, Definitions B.2–B.3, Table 1, Section 5) and `arXiv:2602.03381v2` (Theorem 4.4, p. 7), discloses replay script limitations and Lean 4 scope, and frames $\rho_c$ strictly as a sharpness witness for Corollary 4.10.

## 1.0.0-rc2 (2026-12-24)
- Corrected the title of `arXiv:2602.03381v2` in bibliography item `PriorDP2026` to *Dynamic Programming for Epistemic Uncertainty in Markov Decision Processes* and aligned the three referencing sentences (post-release pre-flight citation check).
- Refreshed `SHA256SUMS` and rebuilt the PDF and reproduction archive.

## 1.0.1-rc1 (2026-12-24)
- Applied proof-completeness, citation, and clarity revisions following post-release review of v1.0.0 (`10.5281/zenodo.25586915`, Concept DOI `10.5281/zenodo.25586914`):
  - Clarified Theorem 4.9 continuity hypotheses (`either left- or right-continuity at constants`, plus law-invariance and monotonicity) in the Abstract and Section 1, quoted Section 5 wording directly, and fixed Condition 1/2 order in Section 2.
  - Stated explicit monotone convergence ($X_n \uparrow 0$, $Y_n \downarrow 0$ a.s.) in Lemma 1(3).
  - Completed the Theorem 1 proof: added $(3) \implies (4)$ via $sa$-product explore-then-exploit MDPs, cited Steps 1--2 of the proof of Corollary 4.10 (eqs. (17)--(18), p. 24) with attainment by continuity, added the pointwise bound $\lambda X_1 + (1-\lambda)s \le \max(X_1,s)$ in Step 2, justified $q\in(0,t]$ and convergence $\lambda_k \to 1$ in Step 3 ($0<c<\infty$), and derived $u_m \downarrow 0$ from $q(t)=t$ for every $t>0$ in Step 3 ($c=0$).
  - Tightened Theorem 3 proof (finite state/action spaces, bounded rewards, $\gamma\in[0,1)$; partition-disjointness argument for non-component-wise $s$-rectangularity; explicit visited sets for trajectory-wise $s$-rectangularity) and added a Remark contrasting $\mathcal{P}_{\mathrm{hedge}}$ with Table 1 and Proposition 3.7.
  - Clarified Section 6 checker scope, tightened the Section 7 Open item (requiring full constant normalization $\rho(d)=d$, noting the degenerate $\frac{1}{2}\essinf$ counterexample without it) and fixed the Decisive step formula to $\lambda t + (1-\lambda)s$.
  - Added authors and venue (`ICML 2026`) to bibliography entry `PriorDP2026`.
- Recompiled `paper/main.pdf`, re-ran verification suites, and refreshed `SHA256SUMS`.
