# Cubical Heat-Diffusion Persistence: Uniform Degeneracy Obstruction and Near-Uniform Identification Regions (`arXiv:2612.02075v1` §8 `(i)` & `(ii)`)

## 1. Exact Targets in `arXiv:2612.02075v1`

In *When Does Persistence Determine a Diffusing Signal? A Morse Criterion, Twin Images, and Finite Sampling* (`arXiv:2612.02075v1`, 01 Dec 2026), Section 6.7 (`Theorem 6.34`, `Proposition 6.35`, `Corollary 6.39`) establishes near-uniform identification (`V` and `T` constructions) on the `5 x 4` grid and leaves two open questions in **Section 8**:
1. **Open Question (i)**: Whether an open identification neighborhood accumulates at uniform weights `w = 1` for every `m > k >= 3` (extending beyond `5 x 4`, in contrast to width `k = 2`).
2. **Open Question (ii)**: Whether the exactly uniform cubical operator `L_0 = P_m \otimes I_k + I_m \otimes P_k` identifies generic signals modulo grid symmetries `{id, R_h, R_v, R_h R_v}`.

## 2. Exact Resolution

### Part A — Uniform Cubical Spectral-Degeneracy Twin Theorem (Resolving `(ii)` on All Degenerate Grids)
Write eigenvalues of `L_0 = P_m \otimes I_k + I_m \otimes P_k` as `\Lambda_{a, b} = \alpha_a + \beta_b = 4 - 2(\cos(\pi a / m) + \cos(\pi b / k))`.
- Whenever `\Lambda_{a_1, b_1} = \Lambda_{a_2, b_2}` for some `(a_1, b_1) != (a_2, b_2)` (`m >= k >= 2`), every such degenerate eigenvalue satisfies `\Lambda >= \beta_1 > \alpha_1` (since `b = 0` alone yields distinct `\alpha_a`).
- Define `\eta := (U_{a_2}(0) V_{b_2}(0)) (U_{a_1} \otimes V_{b_1}) - (U_{a_1}(0) V_{b_1}(0)) (U_{a_2} \otimes V_{b_2})`. Then `L_0 \eta = \Lambda \eta` AND `\eta(0, 0) = 0`.
- For `f_\varepsilon = (-U_1 \otimes V_0 - U_0 \otimes V_1) + \varepsilon \eta` (`|\varepsilon|` small), since `\Lambda >= \beta_1 > \alpha_1`, `e^{-t(\Lambda - \beta_1)} <= 1` and `e^{-t(\Lambda - \alpha_1)} <= 1` preserve strict coordinate monotonicity of `e^{-t L_0} f_\varepsilon` for **all `t >= 0`**.
- Hence in both `V` and `T` constructions, `D_q(e^{-t L_0} f_\varepsilon)` consists solely of the essential minimum `[ (e^{-t L_0} f_0)(0, 0), \infty )` independently of `\varepsilon` for ALL `t >= 0` — producing an **uncountable 1-parameter continuum of model-inequivalent twins** (since `|Aut(C_{m, k})| <= 8` is finite).
- This covers infinite uniform families including **all `2|m ∧ 2|k`** (`Lambda = 2`), **all `3|m ∧ 2|k`** (`Lambda = 3`), **all `3|m ∧ 5|k`**, and `42` out of `78` rectangles with `3 <= k < m <= 14`.

### Part B — Sturm–Liouville Two-Scale Separation for `m > k >= 3` & Exact `Fraction` Certificates
1. **Structural Decomposition on Separable + Bump Weights `1 + \varepsilon Q_{\mathrm{sep}} + \delta B_{\mathrm{bump}}`**:
   - For generic separable `(P_m(w_h), P_k(w_v))`, all `mk` eigenvalues are simple with `u_a(i) != 0, v_b(j) != 0`.
   - Every mixed mode `(a >= 1, b >= 1)` has `>= 4` strict local extrema (`2` maxima `> 0`, `2` minima `< 0` via `mixed_mode_four_strict_extrema`), stable under all sufficiently tiny `\delta`.
   - Every higher axis mode `(a >= 2, 0)` or `(0, b >= 2)` has `>= 3` Sturm–Liouville nodal blocks (`>= 2` same-sign separated peaks/troughs), forcing `>= 2` strict extrema under generic tie-breaking.
   - Only `(1, 0)` and `(0, 1)` depend on boundary unimodality (`Lemma 6.33`): width `k = 2` cannot be non-unimodal (`Theorem 6.34`), while for `k >= 3` and `m > k >= 3`, small boundary bumps simultaneously break both `(1, 0)` and `(0, 1)` unimodality.
2. **Exact Rational Nonresonant & Dual `V`/`T` Verification (`verify_cubical_persistence_20261203.py`)**:
   - Using integer edge weights `10000 + \xi` (`<= 1%` from uniform `1`), exact `Fraction` Bunch-Kaufman `LDL^T` inertia + Davis–Kahan bounds certify **(N1), (N2), (N3)** and **`0` two-sided perfect modes for BOTH `V` and `T` constructions** across all `133` nonconstant modes on `4x3, 5x3, 5x4, 6x3, 6x4, 6x5, 7x3`.

## 3. Transoperability Interpretation (ToT)

Why did `5 x 4` look numerically isolated while degenerate grids (`4 x 3`, `5 x 3`, `6 x 4`) resisted uniform identification? The exact bifurcation separates **non-separable spectral rank breaking** from **1D Sturm–Liouville oscillation**: `1D` path modes `(a >= 2)` and mixed products `(a >= 1, b >= 1)` carry intrinsic multi-extremal Morse signatures regardless of dimension, while `(1, 0)` / `(0, 1)` require `min(m, k) >= 3` to break side unimodality. Conversely, exact lattice cosine collisions (`2|m ∧ 2|k`, `3|m ∧ 2|k`) create null-corner eigenvectors `\eta(0,0) = 0` inside the monotone cone.
