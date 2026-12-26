# Mapping Document — `ENOCH_DATING_RESOLUTION`

STATUS: COMPLETE

## 1. Original Problem vs. Mathematical & Algorithmic Representation
- **Source Problem:** Popovic et al. (2025), *PLOS ONE* 20(6): e0323185 (`doi:10.1371/journal.pone.0323185`), trains Bayesian Ridge regression (`Enoch`) on `20` PCA components of `465`-dimensional `Hinge` contour-angle features from `24` radiocarbon-dated manuscripts (`62` fragment images excluding `4Q52`, `64` including `4Q52`) and applies the predictor to `135` undated Dead Sea Scrolls while citing `27.9–30.7` yr MAE and sequential ordering limitations.
- **Exact Coverage Representation:**
  - A test scroll feature vector $y \in \mathbb{R}^{20}$ is **interpolated** by the training manifold iff $\exists \lambda \ge 0,\ \sum_{i=1}^{62} \lambda_i = 1,\ \sum_i \lambda_i x_i = y$.
  - Failure of this LP certifies strict **extrapolation** ($y \notin \mathrm{conv}(X_{\mathrm{train}})$), witnessed constructively via an exact rational/integer-quantized ($10^6$ scale) **Farkas separating hyperplane** $(w, t)$ satisfying $\max_i \langle w, x_i \rangle \le t < \langle w, y \rangle$.
- **Lean 4 Mapping (`proof_files/EnochHullResolution.lean`):**
  - `sumN`, `dot`, `weightedSum` encode exact finite inner products and barycentric sums over `Nat -> Int`.
  - `farkas_hull_exclusion` proves universally that whenever `∀ i < n, dot d w (xs i) <= t` and `t < dot d w y`, no nonnegative integer weights `lam` summing to `D > 0` can satisfy `weightedSum n lam xs j = D * y j`.
  - `temple_scroll_11Q19_outside_hull` instantiates `farkas_hull_exclusion` on the actual quantized 20D PCA vectors of all `62` Enoch C14 training samples and `11Q19_Brill2293_cleaned` (`y11Q19`) via kernel `decide`.
  - `strictOrder Delta f u v` (`f u + Delta < f v`) models disjoint uncertainty-band chronological ordering (`strictOrder_irrefl`, `strictOrder_asymm`, `strictOrder_trans`, `incomparable_within_band`).
- **Python Mapping (`verification/verify_historia_enoch_v1.py`):**
  - Loads `inputs/enoch_c14_hinge_inputs.json` (self-contained Zenodo `13319794` data), recomputes SVD PCA-20 (`96.67%` variance), runs exact `linprog` hull checks across dimensions `2, 5, 10, 20` plus positive controls on all `62` training points (`0/62` false positives) and centroid, verifies all `135/135` quantized Farkas inequalities in `witnesses/enoch_159_coverage_table.json`, compares image-level LOO (`41.50 yr`) vs. fold-internal-PCA manuscript-grouped LOMO (`61.13 yr` image / `58.53 yr` manuscript MAE), checks `corr(d_hull, mean_std) = 0.9569`, and counts comparable chronological pairs (`3879/9045` at `60 yr`, `1648/9045` at `2*lomo_ms_mae = 117.06 yr`).
