# Changelog

## [1.0.4] - 2027-01-02
### Fixed
- **Theorem 1 (`K_1` boundary):** Added the missing `K_1 >= 1` condition in the statement and proof so `4L_0 R^2 / K_1^2` is always well-defined (post-release review).
### Changed
- **Abstract & Theorem 3 clarity:** Stated the acceptance-oracle assumption `H_k <= H_bar` and defined `c_0 := H_bar Delta_0 / kappa^2` directly in the Abstract; added one sentence in Theorem 3 noting that `B(b)` bounds the idealized real-length cost rather than an implementable schedule for `b != 2`.
- **Theorem 2(a)–(b) constants:** Tightened the stated terminal bounds to match the proved inequalities directly: `c <= 1/32` (`2c <= 1/16`) in Theorem 2(a) and `c <= 5/384 < 1/64` in Theorem 2(b).
- **Verification coverage note:** Noted explicitly in the Verification section that the `c_0 < 1` regime of MOD2 and MOD4 is covered by the analytic proof only.
- **Metadata:** Bumped to `1.0.4` and recorded prior public version `v1.0.3` (`10.5281/zenodo.25868318`).

## 1.0.3 (January 1, 2027)
- Post-release review repair above public version `1.0.2` (DOI `10.5281/zenodo.25857862`; prior `1.0.1` DOI `10.5281/zenodo.25848884`; prior `1.0.0` DOI `10.5281/zenodo.25828237`; concept `10.5281/zenodo.25828236`):
  - **Theorem 3 (statement and proof):** Corrected the cycle-`0` admissibility threshold from `c_0 <= 1/2` to `c_0 <= 1/(2b^2)` in both the theorem statement and the second paragraph of its proof.
  - **Title (`paper.tex`, `pdftitle`, `CITATION.cff`, `README.md`):** Replaced "eliminate known optimal values" with "remove the need for a known optimal value".
  - **Verifier (`verify_lc_rh_agn.py`, `MOD4`):** Removed draft comments, ran downward induction through `j = 0` with exact per-epoch error `2^j / 192` (scaled integer units `c_384 = 384 c`), and verified the terminal floor `c <= 1/64` (`c_384 <= 6`).
  - **Metadata & house formatting:** Placed the standardized `Use of AI tools.` disclosure as the last unnumbered paragraph before References, bumped version to `1.0.3`, and omitted top-level `doi:` in `CITATION.cff` for the release candidate.

## 1.0.2-rc1 (January 1, 2027)
- Post-release review repair above public version `1.0.1` (DOI `10.5281/zenodo.25848884`; prior `1.0.0` DOI `10.5281/zenodo.25828237`; concept `10.5281/zenodo.25828236`):
  - **Theorem 3 / Abstract (3) / Open Questions (CRITICAL):** Separated the $r=0$ cycle cost ($b/(b-1)$) from $r\ge 1$ ($\sqrt{2c_0}\,b^4/(b-1)^2$), correcting the worst-case bound to $B(b)=\max\{b/(b-1),\,\sqrt{2c_0}\,b^4/(b-1)^2\}$. Proved that $b=2$ is the unique global minimizer if and only if $c_0\ge 1/128$, and that for $0<c_0<1/128$ the unique minimizer is the root $b_*>2$ of $b_*-1=\sqrt{2c_0}\,b_*^3$.
  - **Setting:** Stated the acceptance-oracle assumption for $H_k>0$ explicitly (without claiming a backtracking or smoothness-based finder).
  - **Theorem 1 proof:** Added subproblem coercivity/uniqueness of $v_k$, noted the $1$-Lipschitz assumption on $\varphi$ is unused, and inserted the convexity step $g(z_k)\le (1-a_k)g(x_{k-1})+a_kg(v_k)$.
  - **Theorem 2(b) / Abstract (2):** Added the explicit iteration bound $\max\{1,32\sqrt{c_0}\}$ to reach $c\le 1/64$.
  - **Minor updates:** Clarified $(L_0,L_1)$-type control as an unproved oracle assumption, noted MOD3 checks only the finite-grid factorization (not small-$c_0$ bound dominance), added NeurIPS 2017 to Roulet--d'Aspremont, updated the AI-tools disclosure wording, and bumped version to `1.0.2-rc1` (no top-level `doi:` in `CITATION.cff`). Verifiers and Lean file are unchanged from `1.0.1`.

## 1.0.1-rc1 (January 1, 2027)
- Added complete Setting section defining `f = phi(F(x)) + g(x)`, minorizing model, `x_0 = v_0 in dom g`, `A_k = A_{k-1} + alpha_k`, `H_k alpha_k^2 = A_k`, `a_k = alpha_k / A_k`, `Delta(x)`, `R`, `kappa`, `H_bar`, `e_k`, `E_bar`, and `c = H_bar Delta / kappa^2`.
- Replaced unproved theorem statements with full proofs of Theorems 1 (local-curvature weights and spike-forgetting condition `H_k <= 2L_0` on `K_1` steps), 2 (reverse-halving restarts in the exact and bounded-acceptance-slack regimes), and 3 (unique minimization of the real-length analysis bound `sqrt(2 c_0) b^4 / (b - 1)^2` at `b = 2`).
- Added Remark clarifying the sharp-cone step decrease (`kappa^2 / H` for `f` vs. `kappa^2 / (2H)` for the model value including the proximal term).
- Corrected bibliography titles for Yudin and Gasnikov (`arXiv:2612.00355v1`, `arXiv:2612.45365v1`) and added Roulet and d'Aspremont (`arXiv:1702.03828`).
- Hardened `verify_lc_rh_agn.py` CLI parsing so invalid flags or out-of-range `--negative` values exit `2`.
- Removed page-1 own-DOI banner on the release candidate and ensured topic keywords appear before house keywords in `paper.tex`, `pdfinfo Keywords`, and `CITATION.cff`.

## 1.0.0 (December 31, 2026)
- Initial release candidate manuscript (`1.0.0`): local-curvature adaptive weights, reverse-halving restarts without known `f_*` for sharp minorized problems, the floor under an acceptance slack of at most `kappa^2 / (192 H_bar)`, and `b=2` as the minimizer of the analysis bound among real-length schedules.
- Includes dual-mode pure-integer Python 3 verifier plus companion C99 and Lean 4 files.
