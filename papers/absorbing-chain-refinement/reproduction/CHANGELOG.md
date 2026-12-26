# Changelog

## 1.0.4 — 24 December 2026
- Post-release review delta repair (CRITICAL mathematical fix):
  - Fixed Proposition `prop:criteria` (1) and its proof: replaced the false equivalence `A_inf > p_ver <=> A_2 > A_1` (missing `-p(1-p)(alpha-beta)beta` term in the numerator identity; counterexample `(1/10,1/10,1/5,0,1)` gives `A_2-A_1=0` while `A_inf=1/10 > 1/19 = p_ver`) with the exact threshold criterion and closed-form gap `A_inf - p_ver = alpha*beta*[(A_2-A_1)-p(1-p)(alpha-beta)] / [Delta*(p*alpha+(1-p)*beta)]`, equivalently `A_2 > A_ind(2)`.
  - Updated the Abstract, Introduction contribution sentence, and Open Questions (`Settled`) to match the corrected threshold criterion.
  - Extended `verify_absorbing_chain.py` with `dominance_threshold_and_gap_grid` (1,600-tuple rational grid plus counterexample `(1/10,1/10,1/5,0,1)`) and `expected_absorption_steps` (`SUMMARY PASSED=26 FAILED=0 MUTATE=0`, `--mutate 1..4` exit `1`), and updated the usage docstring to `--mutate {1,2,3,4}`.
- Cover, prose, and attribution fixes:
  - Removed the duplicate broken DOI fragment on page 1 and added `www.transoperability.org` to the author block alongside `www.transoperability.com`; updated version/date to `1.0.4` (`24 December 2026`), Concept DOI `10.5281/zenodo.25524055`, and previous version `10.5281/zenodo.25579877`.
  - Added the 3-line proof of Corollary `cor:and-budget` (specifying budget at least `1` and smaller than `m`), clarified deterministic confidence ordering in Theorem `thm:voting`, added the expected verification-step formula `E[T]` remark, narrowed the Han (2026) contrast to credit continuous crossover depth, and aligned Abstract Kemeny--Snell year wording (`1976; first edition 1960`).
  - Metadata note: the Zenodo record description should cite `arXiv:2502.14565` for ReVISE.

## 1.0.3 — 24 December 2026
- Post-release review delta repairs addressing all 6 required items (2 critical):
  - Fixed ReVISE empirical citation in Section 1: GSM8K Maj@3 `27.1%` to `31.1%` (was `31.3%`) and MATH Maj@3 `33.2%` to `36.0%` (`arXiv:2502.14565v2`, Introduction). (The Zenodo description should also cite `arXiv:2502.14565`.)
  - Replaced the narrow `"did not find"` novelty statement in Section 1 with explicit prior-art attribution to Kemeny and Snell (1976; first edition 1960), Bayes posterior, Yang et al. (EMNLP 2025, `arXiv:2508.16456`), and Han (2026, `arXiv:2607.13918`); added both references to the bibliography with one-sentence scope distinctions.
  - Unified horizon convention phrasing in Section 2 and Theorem `thm:absorbing` (`verifying drafts 1,...,k-1, accepting the first accepted draft, and outputting draft k unconditionally`).
  - Updated cover author URLs to include both `www.transoperability.com` and `www.transoperability.org`, updated version/date to `1.0.3` (`24 December 2026`) and previous DOI to `10.5281/zenodo.25555216`, aligned `README.md` (`--mutate 1..4`, date, single previous DOI link), `CITATION.cff` (`date-released: "2026-12-24"`), and placed `# Changelog` at the top of `CHANGELOG.md`.
  - Moved `Reproducibility and Scope` after the time-varying verifier extensions section and added `Corollary cor:and-budget`, `Theorem thm:telescoping`, and `Proposition prop:stopping` to the proved list.
  - Cited `wang2024` (Self-consistency, ICLR 2024) in Section 4 as prior art for majority-voting aggregation.
- `verify_absorbing_chain.py` unchanged (`SUMMARY PASSED=24 FAILED=0 MUTATE=0`, `--mutate 1..4` exit `1`).

## 1.0.2 — 23 December 2026
- Post-release review extensions:
  - Section 2 (Corollary `cor:and-budget`): Added exact optimal verifier count for repeated AND-verification under shared blind spot (with tie condition and worked examples `t = 1/21 -> m = 2` and tie at `m in {1, 2}`).
  - New Section (Theorem `thm:telescoping` and Proposition `prop:stopping`): Added finite-horizon telescoping identity comparing time-varying refinement against matched retries, and a global finite stopping horizon enclosure certificate (`T* = 4`, accuracy `5255/8192`, `UB_18 = 46193040046480795/72057594037927936 < 5255/8192`).
- Extended `verify_absorbing_chain.py` with 3 exact-rational checks (`SUMMARY PASSED=24 FAILED=0 MUTATE=0`, `--mutate 1..4` exit `1`).


## 1.0.1 — 2026-12-22
- Previous version: `10.5281/zenodo.25524056` (1.0.0).
- Post-release review corrections:
  - Section 2 (Independent retries, p. 2): corrected off-by-one exponent in $A_{\mathrm{ind}}(k)$ from $(1-q)^k$ to $(1-q)^{k-1}$, noted $A_{\mathrm{ind}}(1)=p$ and $p < A_{\mathrm{ind}}(k) < p_{\mathrm{ver}}$ for $k \ge 2$ when $\alpha > \beta$, and noted exact agreement $A_{\mathrm{ind}}(T) = A_T$ at $r_{01}=r_{11}=p$. Updated `independent_best_of_k` in `verify_absorbing_chain.py` accordingly.
  - Table 1 (`Dip & recover` row): inserted the missing $p_{\mathrm{ver}} = 12/13$ cell so all seven columns align ($A_2 = 143/200$, $A_3 = 7411/10000$, $A_\infty = 62/77$).
  - Theorem 1 ($\alpha = 1$ case and proof): tightened the strict-increase condition from $\rho > 0$ to $0 < \rho < 1$, noting that $P_{\mathrm{AND}}(k) = p_\infty = p$ identically for $\rho = 1$. Updated boundary check B2 in `verify_absorbing_chain.py`.
  - Non-blocking clarifications: specified $\rho > 0$ in the abstract and Open Questions (`Settled`), and listed the worked-example parameters ($p=1/2$, $\rho=1/4$, $\alpha_{\mathrm{vis}}=1/5$, $\alpha=9/10$) in the abstract.

## 1.0.0 — 2026-12-22
- Initial release of "When does sequential self-correction beat independent retries? An absorbing-chain answer".
- Includes full proofs for repeated AND-verification collapse (Theorem 1), closed-form absorbing-chain accuracy and dominance criteria (Theorem 2, Corollary 2.1, Propositions 2.2-2.3), and confidence-weighted voting thresholds for N=2 and N=3 (Theorem 3).
- Ships standalone exact rational verifier `verify_absorbing_chain.py` (21/21 checks, dual-mode byte-identical, 3 negative-control mutations exiting with status 1).
