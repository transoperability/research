# Changelog

## 1.0.3 — 2026-12-22
- Post-release review corrections (applied on top of public 1.0.2, `10.5281/zenodo.25510390`):
  - **Sec. 5 (Symmetric slice $L = 1/2$):** Replaced the refuted conjecture that $2B_{\mathrm{rad}}$ may coincide with the exact extremal width on $L = 1/2$. On $v^*(d) \le v \le d/2$, the exact extremal width equals $W_{\mathrm{kc}} = (2v/d)(d-2v)$, attained by the three-point law on $\{-a, 0, 1/2\}$ with probabilities $\{d/(2a), 1-d-d/(2a), d\}$, $a = 2v/d - 1/2$, and its reflection. Below $v^*(d)$, at $d = 1/10$, $v = 1/75$, the feasible law on $\{-1/10, 1/12, 1/2\}$ with probabilities $\{1/2, 12/25, 1/50\}$ gives $\mathbb{E}[Y^3] = 41/18000$, so $u - \ell \ge 41/9000 > 4/1125 = 2B_{\mathrm{rad}}$. Hence $\min\{W_{\mathrm{kc}}, 2B_{\mathrm{rad}}\}$ is not a valid width bound even for $L = R$.
  - **Abstract, Cor. 1, Fig. 1, Sec. 1, Sec. 5:** Removed the misleading `for L != R` qualifier, clarified the degenerate corner $d = 1/2$ in the Abstract, noted mean-freeness on `LOW_V` is verified across the 97 grid points, defined $v_{2\mathrm{pt},R}$ and marked Witness 3 as off-grid, and updated the Negative Perturbation Test failure list (Witness 3 passes; the seventh failure is the peak-gap factorization).
  - **House metadata & Open Questions:** Updated to full ORCID URL, both project websites, `Previous public version DOI`, `Use of AI tools.`, and the four-part `Open Questions` section.
  - **Verifier (`verify_mmv_dual_vanishing.py`):** Added check `symmetric_slice_ce_and_attainer` (`20/20` checks pass in normal and `-O` modes; `--negative` exits `2` with `PASSED=13 FAILED=7`).

## 1.0.2 — 2026-12-22
- Post-release review corrections (applied on top of public 1.0.1, `10.5281/zenodo.25427507`):
  - **Sec. 1 (Two-point radical width):** Clarified that $2B_{\mathrm{rad}}(d,v)$ is the width of the two mirror two-point laws ($\mathbb{E}[Y^3] = \pm B_{\mathrm{rad}}(d,v)$), giving a *lower* bound $u - \ell \ge 2B_{\mathrm{rad}}(d,v)$ whenever both mirror two-point laws lie in $[-L, R]$; added exact three-point counterexample at $(L, R, d) = (1/5, 4/5, 4/75)$ and feasibility caveat for $(L, d, v) = (1/5, 19/100, 9/100)$.
  - **Abstract, Theorem 2 / Corollary 1, Fig. 1, Table 1, Sec. 5:** Reclassified $\min\{W_{\mathrm{kc}}, 2B_{\mathrm{rad}}\}$ as a mean-free comparison function ($\le W_{\mathrm{kc}}$).
  - **Verifier (`verify_mmv_dual_vanishing.py`):** Added exact rational checks for the $(1/5, 4/5, 4/75)$ counterexample and feasibility caveats (`19/19` checks pass in normal and `-O` modes; `--negative` exits `2`).

## 1.0.1 — 2026-12-20
- Released as 1.0.1: version 1.0.0 was already published (`10.5281/zenodo.25426957`); this is candidate 1.0.0-rc2 under the next version number.
- Initial release proving the Lower-Wall Cusp Impossibility Theorem, universal mean-free rational crossover `v*(d) = d / (4(1-d))`, and `1/16` crossover peak (`17/17` checks pass in normal and `-O` modes; `--negative` exits `2`).
