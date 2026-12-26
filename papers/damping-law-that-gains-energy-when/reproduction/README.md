# A Damping Law That Gains Energy When Sampled, and a Midpoint Rule That Does Not

**Version:** 1.0.3 (prior published v1.0.2: `doi:10.5281/zenodo.25551981`; concept: `doi:10.5281/zenodo.25522352`)
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)

## Overview
This package accompanies the manuscript proving two exact results for a single rotational joint of inertia $I > 0$ under zero-order hold (ZOH) of step size $h > 0$:
1. **Theorem 1 (Damping-independent counterexample):** Evaluating $u = -kq - d(v)\,v$ ($k > 0$, $d \ge 0$) at the step-start state and holding it constant from rest ($v = 0$, $q \ne 0$) raises mechanical energy by exactly $\Delta E = k^3 h^4 q^2 / (8I^2) > 0$, independent of the damping law (e.g., $1/16384\,\mathrm{J}$ at $I = 1/10$, $k = 50$, $h = 1/400$, $q = 1$).
2. **Theorem 2 (Causal implicit midpoint repair):** The causal torque $u = -[k(q + hv/2) + dv]/[1 + kh^2/(4I) + dh/(2I)]$ satisfies the exact discrete energy balance $E(Q, V) - E(q, v) = -h\,d\,w^2 \le 0$ for every $h > 0$ and finite nonnegative history-dependent $d \ge 0$, conserving energy identically when $d = 0$.

## Changes in 1.0.3 (post-release review)
- Retitled Corollary 1 to reflect energy monotonicity failure rather than unconditional port passivity failure, and clarified the physical interface damping term in Colgate and Schenkel (1997).
- Added Kotyczka and Thoma (2021, `arXiv:2104.14153`) to the literature comparison and bibliography; separated Gonzalez (1996) and Hairer, Lubich, and Wanner (2006) attributions.
- Clarified Hwangbo et al. (2019) $400\,\mathrm{Hz}$ data-collection role and noted exact parameter-knowledge and within-step state-dependence assumptions in Scope.
- Corrected Table 1 row `G2_start_rest_counterexample` coverage description (`d` not swept).
- Clarified non-monotone decay and exact $E_1 = 2225/64\,\mathrm{J}$ in Figure 1 caption; replaced internal metadata keywords with technical keywords.

## Reproducing Verification
```bash
python3 -I -B verification/verify_sampled_damping_midpoint.py
python3 -I -B -O verification/verify_sampled_damping_midpoint.py
python3 -I -B verification/verify_sampled_damping_midpoint.py --negative
```
Expected: `STATUS: PASS` (exit `0`) in both standard and `-O` modes with identical stdout (`2700/2700` midpoint identities, `675/675` conservative cases, `108/108` start-from-rest counterexamples, `1/16384 J` worked case, `10/10` softsign damping steps); `STATUS: FAIL` (exit `1`) with `--negative`.

## Contents
- `paper/main.tex` — LaTeX manuscript source
- `paper/main.pdf` — compiled PDF (Version 1.0.3)
- `paper/figures/fig_energy_comparison.png` — 300 DPI comparison figure
- `verification/verify_sampled_damping_midpoint.py` — read-only exact rational stdlib verifier
- `raw/make_fig_energy.py` — figure generation script (shipped for reproducibility, not run by verifier)
- `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `CHANGELOG.md`, `SHA256SUMS`

## Use of AI Tools
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613027
