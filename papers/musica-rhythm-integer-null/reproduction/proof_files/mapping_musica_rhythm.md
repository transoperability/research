# Mathematical Mapping — `RHYTHM_INTEGER_NULL`


- **Primary Paper:** Y. Jadoul et al., *"Hidden assumptions of integer ratio analyses in bioacoustics and music"*, `arXiv:2502.04464v1` (2025-02-06), §6 Eq. (17)–(24), §7.


---

## Claim Registry

### C1 — Lean 4 Formalization of Linear-Term Cancellations, Universal `6/5` Inflation Floor & Simplex Growth
- **Status:** `FORMALIZED`
- **Artifact:** `proof_files/RhythmRatioNull.lean` (pure `Init`, Lean 4.35.0, `0 sorryAx`)
- **Verified Theorems:** `phi_num_cancel`, `phi_den_cancel`, `phi_uniform_gt_six_fifths`, `phi_monotonicity_cross`, `eq23_unclamped_negative_witness`, `ratio_2_to_1_crossover_iff`, `ratio_3_to_2_crossover_iff`, `simplex_asymptotic_factor_strictly_increasing`.
- **Matches Paper Definitions:** Roeske `1:1` `[4/9, 5/9]` vs `[2/5, 4/9]` bins (`2502.04464v1` Eq. 23–24) and `1:1`, `3:2`, `2:1` densities (`Eq. 19`).

### C2 — Bounded Uniform Boundary Corrections, Refractory Closed Forms & $n$-Simplex Compounding Theorem
- **Status:** `REPORTED`
- **Artifact:** `proof_files/musica_rhythm_proof.md`
- **Key Results:**
  1. Exact correction to Eq. (22) fourth branch (`b/(a+b) <= r <= 1`) and full piecewise characterization of $\Phi_{1:1}(c)$ across $c \in (1, \infty)$.
  2. Closed-form density & CDF for shifted-exponential refractory Poisson (`1 + 2\kappa` at `1:1`) and Gamma($k$) (`> 1` iff $k > 1$).
  3. Exact $n$-interval simplex inflation formula $\Psi_{1^n}(c) = \frac{n^{n-1}}{(n-1)!}\frac{c^n-1}{(c-1)^n}$.

### C3 — Exact Rational Grid, Refractory MC/Quadrature, 3-Simplex & Sample-Size Threshold Witnesses
- **Status:** `WITNESS_VERIFIED`
- **Artifacts:** `verification/verify_musica_rhythm_v1.py`, `witnesses/musica_rhythm_witnesses.json`
- **Scope:** Exact `Fraction` verification over 10 interval ratios $c \in [6/5, 20]$ plus unclamped Eq. (23)–(24) counterexamples, 5 Refractory Poisson $\kappa$ values (quadrature + 50k MC), 5 Gamma shapes $k=1..5$, 4 simplex orders $n=2..5$ (plus 100k MC confirming `~31.5x` at $n=3, c=2$), and false-positive sample threshold $N^*(\alpha=0.05, c)$.

STATUS: COMPLETE
