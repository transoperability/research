# ROUND 36 BLIND SEALED PREDICTIONS — `enoch-dating-resolution`

- **Timestamp (Before Any Computation):** `2026-11-28 17:13 KST`
- **Target:** `enoch-dating-resolution` (Popović et al. 2025, *PLOS ONE* 20(6): e0323185; `Zenodo 10.5281/zenodo.13319794` + `10.5281/zenodo.10998958`)
- **Rule:** Sealed via `shasum -a 256` PRIOR to fitting any Enoch regression model, computing any PCA projection / convex-hull distance on the `135` test scrolls, or running manuscript-grouped cross-validation.
- **No Exposure:** Only read `README-FINAL.md`, `main.py`, `models.py`, `pca_for_dating.py`, `LOO.py`, `utils.py`, `internally_dated_201222.csv`, `scroll_names_train_c14.txt`, and directory counts (`64` train C14 files, `94` cleaned train files, `135` test files, `465`-dim Hinge vector). No test-set predictions or hull distances computed yet.

---

## Predictions (Concrete & Falsifiable)

### P1. High-Dimensional Convex-Hull Non-Coverage in 20D PCA Space
In Enoch's default `Hinge` feature pipeline (`main.py`: `n_pcs['Hinge'] = 20`, trained on `N = 62` or `64` C14 images from `23`–`24` manuscripts):
1. **In $\mathbb{R}^{20}$ (the actual Bayesian Ridge input space):** Strictly **> 90% ($\ge 122 / 135$)** of the `135` undated test scrolls lie **strictly outside** the training convex hull $\mathrm{conv}(X_{\mathrm{train}})$ (`C14_wo_4Q52` and `C14_w_4Q52`).
   - *Falsification:* If `< 50%` (`< 68 / 135`) lie outside $\mathrm{conv}(X_{\mathrm{train}})$ in $\mathbb{R}^{20}$, P1 is falsified.
2. **In $\mathbb{R}^5$ (top 5 PCs only):** Strictly **$\ge 25\%$ ($\ge 34 / 135$)** of the `135` test scrolls remain strictly outside $\mathrm{conv}(X_{\mathrm{train}})$.
   - *Falsification:* If `< 10%` lie outside in $\mathbb{R}^5$.

### P2. Exact Rational Farkas Separating Hyperplane Certificates
Every test scroll classified as outside $\mathrm{conv}(X_{\mathrm{train}})$ admits an exact dual Farkas separating hyperplane $(w_j, t_j) \in \mathbb{Q}^d \times \mathbb{Q}$ satisfying $\max_{i} \langle w_j, x_i \rangle \le t_j < \langle w_j, y_j \rangle$, providing an independently verifiable rational witness of extrapolation and Euclidean hull-distance lower bound $d_{\mathrm{conv}}(y_j) > 0$.

### P3. Image-Level vs. Manuscript-Level Cross-Validation Leakage
In `LOO.py` and `main.py`'s `KFold`, splitting is done at the **image** level even though `24` C14 manuscripts are expanded into `62`–`64` fragment images (e.g., `11Q5` has `9` images, `4Q27` has `6`), and PCA is fit across all training images before splitting:
- **Prediction:** Recomputing out-of-sample MAE via **Leave-One-Manuscript-Out (LOMO)** (refitting PCA inside each fold and grouping all images sharing a manuscript prefix) yields a **strictly higher MAE** than ungrouped image-level LOO/KFold by **at least $+4$ years** (and **$\ge +10\%$** relative increase).
- *Falsification:* If LOMO MAE is $\le$ image-level LOO MAE (or differs by $< 2$ years), P3 is falsified.

### P4. Extrapolation Variance Growth & Partial-Order Resolution Bottleneck
1. In Bayesian Ridge (`models.py`), predictive variance $\sigma^2(x)$ increases monotonically with Mahalanobis / out-of-hull distance from the training distribution, and **clipping negative predicted bin probabilities** (`clip_and_scale_probabilities`) masks structural model mismatch on out-of-hull scrolls.
2. Under an uncertainty-interval **strict partial order** ($u \prec v \iff \hat{d}(v) - \hat{d}(u) > 2 \cdot \mathrm{MAE}_{\mathrm{LOMO}}$), **strictly fewer than 55%** of all $\binom{135}{2} = 9,045$ pairs of undated scrolls are strictly ordered (i.e., over 45% are incomparable inside resolution noise).

### P5. Lean 4 Formalization Guarantee
We can formalize in **pure `Init` Lean 4 (`0 sorryAx`)** both:
1. **Exact Farkas Convex-Hull Exclusion Soundness:** For rational/integer scaled training vectors $\{x_i\}$ and query $y$, if $\forall i,\ \langle w, x_i \rangle \le t$ and $\langle w, y \rangle > t$, then $\forall \lambda_i \ge 0,\ (\sum_i \lambda_i = 1 \implies \sum_i \lambda_i x_i \neq y)$; and
2. **Resolution Partial-Order Axioms:** For any threshold $\Delta \ge 0$ and predicted ages $f : S \to \mathbb{Z}$, the relation $R_\Delta(u,v) \equiv (f(u) + \Delta < f(v))$ is irreflexive, asymmetric, and transitive, while non-comparable pairs cannot certify sequential ordering independent of $^{14}\mathrm{C}$.
