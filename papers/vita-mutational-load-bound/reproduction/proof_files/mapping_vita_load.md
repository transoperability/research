# Theorem-to-Lean & Verifier Mapping (`VITA_MUTATIONAL_LOAD_BOUND`)

STATUS: COMPLETE

- Target: the author's dated target note `VITA-genome-functional-fraction-bound`
- Primary texts: Graur (2017 `PMC5570035`, 2019 Corrigendum `PMC6836708`), Galeota-Sprung–Sniegowski–Ewens (2020 `PMC7151545`), Rands et al. (2014 `PMC4109858`), Eory et al. (2010 `PMID 19759235`).
- Proof document: `proof_files/vita_mutational_load_proof.md`
- Lean formalization: `proof_files/MutationalLoadBounds.lean` (pure `Init`, Lean `4.35.0`, zero `sorry`, zero axioms)
- Independent verifier: `verification/verify_vita_load_v1.py` + `witnesses/vita_mutational_load_witnesses.json`

| Claim / Section in Proof | Formalized / Verified Statement | Artifact Symbol / Check | Status |
|---|---|---|---|
| **C1 / Thm 1–2** (Gaussian Overshoot & $m=z^2$ Boundary) | `z^2 * (n*u*s) > (2*n*u)^2 <-> 4*n*u < z^2 * s` (`AM < 0`), plus boundary equality at `4*n*u = z^2*s` | `MutationalLoadBounds.gaussian_overshoot_iff_negative_am`, `boundary_equality_at_m_eq_z2` | FORMALIZED |
| **C1 / Thm 3** (Corrigendum Diploidy Doubling) | Setting `g = 2*L` in `2*mu*g` gives `4*mu*L = 2*(2*mu*L) > 2*mu*L` | `MutationalLoadBounds.corrigendum_doubles_diploid_exponent` | FORMALIZED |
| **C1 / Thm 4–5** (Crossover Monotonicity & Observed-Load Ratio) | `f_fin / f_ideal = 2*LW/(z^2*s)` decreasing in `s`, and `lnOneMinusLInv > lnFmax` preserves observed-to-ideal ordering for all `C, u, g > 0` | `finite_to_ideal_strictly_decreasing_in_s`, `obs_exceeds_ideal_iff_log_gt` | FORMALIZED |
| **C1 / Thm 6** (`Rands 8.2%` Exclusion of `mu = 1e-8`) | At `f = 82/1000`, `g = 6.114e9`, `mu_scaled = 100` (`1e-8`), `ln(2)*10^7 < mu_scaled * f_milli * g_mega` | `MutationalLoadBounds.rands_82_rules_out_high_deleterious_rate` | FORMALIZED |
| **C2** (Dominance Variance Cube-Root Valley Law & GSSE/Graur Reconciliation) | Exact Wright–Fisher variance $\sigma_{\mathrm{site}}^2(u,s,h)$ drops $>40\times$ below $u s$ near $h_* \approx (u/s)^{1/3}$; repairs `GSSE Eq. (20)` breakdown & `L121` sign omission | `proof_files/vita_mutational_load_proof.md` §3–4 + `verify_dominance_variance_valley()` | REPORTED |
| **C3** (176-Cell `6.144e9` Forensic Check, GSSE Table 1 + Overshoot, Exact Valley & `8.2%` Witnesses) | `g=6.114e9` fails `128/176` vs `g=6.144e9` matches `176/176` (`<=1.5%`); GSSE `18/18` cells + overshoot witnesses + `sigma^2/(us) <= 0.025` valley + `obs_ratio = 6.64386` | `verify_vita_load_v1.py` vs `witnesses/vita_mutational_load_witnesses.json` | WITNESS_VERIFIED |
