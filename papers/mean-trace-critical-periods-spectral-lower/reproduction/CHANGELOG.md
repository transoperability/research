# Changelog

## 1.0.3 — December 25, 2026
Revisions following post-release review of v1.0.2 (`10.5281/zenodo.25618064`):
- Corrected the `gamma` factor in Theorem `thm:workcap` from `kappa` to `kappa/gamma` and updated the proof note to explain dissipation scaling at constant `C`.
- Updated `code/check_independent_gyrator_stiffness.py` docstring (Section B) and Section E to verify the corrected `m0 = 2 sqrt(T1 T2)`, `P_ZX`, and work-cap quadratic (noting `gamma != 1` scaling is outside the `gamma = 1` algebraic check).
- Fixed reachability rescaling in Theorem `thm:trace` and spectral rescaling to include simultaneous time rescaling `(C, K, t) -> (alpha^-1 C, alpha K, alpha t)` with explicit slack factor `alpha`.
- Added explicit mean-trace hypothesis to Lemma `lem:trace-elim` and general constant-`C` cancellation step to Theorem `thm:trace` proof.
- Removed erroneous "upper half-plane chart" credit to Zhao–Xu from Acknowledgments (consistent with the Method credit paragraph).
- Applied recommended and metadata polish: Lemma `lem:trace-geom` title, Theorem `thm:asymp` regularity/scope note, Section 5 figure/checker descriptions, Open Q2 sampled peak wording, cleaned `pdfkeywords`, removed HTTP 429 note from prior-art sweep, and aligned author block to `transoperability.com` and `transoperability.org`.

## 1.0.2 — December 25, 2026
Revisions following post-release review of v1.0.1 (`10.5281/zenodo.25609089`):
- Corrected Theorem `thm:trace` proof step 1: the true area-to-flux density ratio is `(T1 + T2 r^2)/|X| >= 2 sqrt(T1 T2)` (not `m = (sqrt T1 + sqrt T2)^2`, which fails at `T1=4, T2=1, (X,Y)=(2,0.1)` with `4.005 < 9` and at `(1,1)` with `6 < 9`). The weighted-metric proof rigorously recovers Zhao–Xu Eq. (42) (`P_ZX`) and its quadratic work cap under the mean-trace constraint, while `P_trace` is presented as a constructive upper bound and conjectured exact threshold (closing `P_ZX < P <= P_trace` remains open).
- Fixed the stiffness trace formula in Section 2 to `A = (E_+ - q u)/(2 C h^2) - Cdot/(2 C) + (u udot + v vdot)/(2 h^2)` and restricted `W = qF/2 - D` and lower-bound theorems explicitly to constant normalized scale `C` (noting the extra `Cdot^2/C` dissipation and `1/C`-weighted trace budget for time-varying `C(t)`).
- Updated Theorem `thm:asymp` asymptotic closures from `lim = 1` to `limsup <= 1` (with equality conditional on the respective global estimates) and labeled Figure 1 and Table 1 `LB` as conditional benchmarks.
- Corrected Zhao–Xu (`arXiv:2612.36089v1`) attribution: Eq. (41) is the trace bound `2 kappa >= k_B tr(Theta Sigma^-1) >= 2 k_B sqrt(T1 T2)/D_min`, Eq. (42) is `P_ZX`, work bound is `W <= P kappa E_+ / gamma`, removed HTTP 429 disclaimer, and distinguished our `(X,Y)` chart from Zhao–Xu's `(U,H)=(u,h)` and inversion charts.
- Added pointwise perimeter-trace identity `lambda_tr(Xdot^2 + Ydot^2) = S[udot^2 + vdot^2 + (u udot + v vdot)^2/h^2]` with `int S = int tr K` in Theorem `thm:trace` step 2, regularity hypotheses in Theorem `thm:trace` statement, and simple-loop / subadditivity conditions for Bol–Fiala.
- Updated `code/check_independent_gyrator_stiffness.py` Section B to verify the true area-to-flux density ratio and counterexample `4.005 < 9`, and updated its printed label accurately.
- Added `CITATION.cff`, aligned domain to `www.transoperability.com`, noted `lambda_rad` non-smoothness at `r=0`, dropped the coarse `tau_*` bracket in favor of the exact algebraic characterization, and updated `SHA256SUMS`.

## 1.0.1 — December 24, 2026
Revisions following post-release review of v1.0.0 (`10.5281/zenodo.25576012`):
- Added explicit upper half-plane chart transformation `(X, Y) <-> (C, u, v)`, inverse map, Jacobian, and work-flux-dissipation decomposition derived from the Lyapunov equation.
- Expanded the proof of Theorem 3 (`P_trace`) and added the aligned infinitesimal ellipse reachability proof establishing `W > 0` for all `P > P_trace(tau)`.
- Added the general small-circle spectral period formula `P_sc(tau; u_0, v_0)` specializing to `P_explicit(tau)` and `P_gold(tau)`.
- Clarified the scope of Theorem 6 (`P_spec`) and restricted Lemma 2(2) to `X > 0`.
- Added regularity hypotheses to Lemma 1 and missing bibliography entries (Movilla Miangolarra et al. 2021, Ventura Siches et al. 2024, Filliger-Reimann 2007).
- Bundled `code/optimize_small_circle.py` and updated Table 1 to its reproducible two-stage optimization output.
- Added Concept DOI (`10.5281/zenodo.25576011`), `www.transoperability.com`, topical `pdfkeywords`, and clarified the Lean 4 theorem count (14 theorems: 2 auxiliary lemmas + 12 main cleared-denominator identities).
- Updated `SHA256SUMS` and `README.md`.
