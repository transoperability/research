# Unified Mutational Load Phase Diagram: Corrigendum Forensics, Gaussian Extreme-Value Overshoot, and Dominance Variance Valley

**Target:** the author's dated target note `VITA-genome-functional-fraction-bound`  
**Primary Sources:** Graur (2017, `PMC5570035`) & Corrigendum (2019, `PMC6836708`), Galeota-Sprung–Sniegowski–Ewens (2020, `PMC7151545`), Rands et al. (2014, `PMC4109858`), Eory et al. (2010, `PMID 19759235`).  
**Sealed predictions (the author's dated record, 27 November 2026):** SHA-256 `3eb7b944b75dfdefb20fbc85313366d67e7eb6fe5fb739a918786d0da7798719`.

---

## 1. Forensic Audit of Graur (2017 / 2019 Corrigendum `PMC6836708`)

1. **Corrigendum (`GBE 11(11):3158`, `PMC6836708`):** Graur corrected Eq. (3) from $\bar{w} = (1 - \bar{\mu}_{\mathrm{del}})^n$ to $\bar{w} = (1 - 2\bar{\mu}_{\mathrm{del}})^n$ (thanking B. Galeota-Sprung and P. Sniegowski) and updated `PMC5570035` online in place, retaining $n = f \cdot g_{\mathrm{dip}}$.
2. **Diploidy Double-Counting (`MutationalLoadBounds.corrigendum_doubles_diploid_exponent`):** Because a diploid site spans two homologous base pairs, the diploid locus count is $L_{\mathrm{sites}} = \frac{1}{2} f g_{\mathrm{dip}}$. Under additive single-locus load $2u$ (`GSSE Eq. 5`, Crow–Kimura 1970), whole-genome mean fitness is $(1 - 2u)^{L_{\mathrm{sites}}} \approx \exp(-u f g_{\mathrm{dip}})$. Applying $(1 - 2\mu)^n$ to $n = f g_{\mathrm{dip}} = 2 L_{\mathrm{sites}}$ doubles the exponent to $-2\mu f g_{\mathrm{dip}}$ (equivalently $4\mu L_{\mathrm{sites}}$), squaring the required fertility (`f_2019` halved vs diploid additive).
3. **176-Cell Hidden Constant (`6.144e9` vs `6.114e9`):** Evaluating `(1 - 2*mu)^(-f * g)` across all 176 cells (`16 × 11`) of `PMC6836708` Table 1 reveals that `g = 6.114e9` (cited in Doležel & Greilhuber 2010) mismatches **`128 / 176` cells by $> 1.5\%$** (up to **`44.56%`** at `mu = 1.00e-8, f = 1.00`: `1.6e53` vs `2.3e53`, and `50` vs `51` at `4e-10, 0.80`), whereas `g = 6.144e9` (`1 ↔ 4` digit transposition) reproduces **`176 / 176` cells within `<= 1.5%`** (`0 / 176` mismatches).

---

## 2. Finite-Population Gaussian Overshoot & Exact Crossover Law

In Galeota-Sprung–Sniegowski–Ewens (2020, `PMC7151545`) `Eq. (11)–(12)`, the fittest individual in a population of size $N$ ($z_N \approx \Phi^{-1}(1 - 1/N)$; GSSE sets $z = 5$, while exact $1 - \Phi(z) = 10^{-9}$ gives $z_{10^9} \approx 5.9978$) is modeled as carrying $r = z_N\sqrt{m}$ fewer heterozygote mutations than the Poisson mean $m = \frac{4nu}{s}$ (`n = (1/2)fg`):
$$w_{\max}^{\mathrm{GSSE}}(n, u, s, z_N) \;=\; \exp\bigl(z_N\sqrt{n u s}\bigr), \qquad w_{\max}^{\mathrm{ideal}}(n, u) \;=\; \exp(2nu).$$

### Theorem (Biological Feasibility Clamp & Overshoot Equivalence — Formalized)
Because the heterozygous count $m - z_N\sqrt{m}$ cannot be negative (`AM >= 0`), the Gaussian extreme-value tail holds iff $m \ge z_N^2$. In exact integers (`MutationalLoadBounds.gaussian_overshoot_iff_negative_am` and `boundary_equality_at_m_eq_z2`):
$$w_{\max}^{\mathrm{GSSE}} > w_{\max}^{\mathrm{ideal}} \;\iff\; z_N^2 n u s > (2nu)^2 \;\iff\; 4nu < z_N^2 s \;\iff\; m < z_N^2.$$
For instance, right inside GSSE Table 1's parameter grid (`g = 6.4e9, u = 5e-9, f = 0.02, s = 0.1`), $m = 12.8 < 25$ gives `w_GSSE = 2.45 > 1.896 = All_AA`. Thus the physically consistent finite-population maximum fitness is clamped:
$$w_{\max}^{\mathrm{phys}}(n, u, s, z_N) \;=\; \exp\Bigl(\min\bigl(2nu,\; z_N\sqrt{nus}\bigr)\Bigr).$$

### Theorem (Exact Mutation-Rate-Invariant Crossover)
At any shared fitness tolerance $W_{\mathrm{tol}} > 1$, solving $w_{\max}^{\mathrm{GSSE}} \le W_{\mathrm{tol}}$ vs $w_{\max}^{\mathrm{ideal}} \le W_{\mathrm{tol}}$ gives
$$f_{\mathrm{fin}} = \frac{2 (\ln W_{\mathrm{tol}})^2}{z_N^2 g u s}, \qquad f_{\mathrm{ideal}} = \frac{\ln W_{\mathrm{tol}}}{g u}, \qquad \frac{f_{\mathrm{fin}}}{f_{\mathrm{ideal}}} \;=\; \frac{2\ln W_{\mathrm{tol}}}{z_N^2 \, s},$$
which is **identically independent of both $u$ and $g$**, crossing $f_{\mathrm{fin}} = f_{\mathrm{ideal}}$ at $s_{\mathrm{crit}}(W_{\mathrm{tol}}, z_N) = \frac{2\ln W_{\mathrm{tol}}}{z_N^2}$ (`0.05545` for $W=2, z=5$; `0.03854` for $z=5.9978$), and decreasing strictly in $s$ (`finite_to_ideal_strictly_decreasing_in_s`). (For $s > s_{\mathrm{crit}}$, hitting $W_{\mathrm{tol}}$ enters the saturated zero-mutation regime $m < z_N^2$ where the two bounds coincide.)

---

## 3. Exact Diploid Dominance Variance Non-Monotonicity & Cube-Root Valley

GSSE (2020) proves $\sigma_{\mathrm{site}}^2 = u s$ at additive $h = 1/2$ (`Eq. 8`) and completely recessive $h = 0$ (`Eq. 15`), yet claims $\sigma_{\mathrm{site}}^2 = 2 u h s$ for general $h > 0$ (`Eq. 20`) — which would vanish as $h \to 0$ — and omits the minus sign in `L121` ($\mu = -\frac{1}{2}n\sum u_i s_i$). Solving exact diploid mutation-selection balance (`(1-2h)s q^2 + h s q = u` for small $q$) gives leading-order variance:
$$\sigma_{\mathrm{site}}^2(u, s, h) \;=\; 2 q^*(hs)^2 + (q^*)^2 s^2, \qquad q^* \;=\; \frac{2u}{hs + \sqrt{h^2 s^2 + 4(1-2h)us}}.$$
This interpolates **non-monotonically**: equaling $u s$ at both $h = 0$ and $h = 1/2$, increasing to $2 u h s$ for $h > 1/2$, and collapsing below $u s$ on $(0, 1/2)$ to a sharp **cube-root valley** at $h_* \approx (u/s)^{1/3}$, where balancing $2 u h s \sim (u/h)^2$ yields
$$\min_{h \in [0, 1]} \sigma_{\mathrm{site}}^2(u, s, h) \;\sim\; 3 \Bigl(\frac{u}{s}\Bigr)^{1/3} u s \qquad \bigl(\approx 0.02356\, u s \text{ at } u = 5\times 10^{-9},\, s = 10^{-2},\; >42\times \text{ drop}\bigr).$$
Exact bisection on the Wright–Fisher fixed point confirms $\sigma^2/(us) = 1.0000$ at $h=0$ and $h=0.5$, $2.0000$ at $h=1.0$, and $0.02356$ at $h_* = (5\times 10^{-7})^{1/3} \approx 0.007937$.

---

## 4. Observed-Load Unification (`Eory 2010`) & `Rands 8.2%` Threshold

Replacing ideal $F_{\max}$ with empirical genetic load $\hat{L} \approx 0.99$ (Eory et al. 2010) multiplies the admissible functional fraction by exact constant factor (`obs_exceeds_ideal_iff_log_gt`):
$$\frac{f_{\mathrm{obs}}}{f_{\mathrm{ideal}}} \;=\; \frac{-\ln(1-\hat{L})}{\ln F_{\max}} \;\approx\; \frac{\ln 100}{\ln 2} \;\approx\; 6.64386 \qquad (\hat{L}=0.99,\; F_{\max}=2),$$
spanning `25×` (`1.88` clamped to `1.0` vs `0.0753`, or `0.9415` vs `0.0377` under Graur's 2× exponent) across $\mu_{\mathrm{del}} \in [4\times 10^{-10}, 10^{-8}]$. Under Rands et al. (2014, `PMC4109858`) constrained fraction $f = 8.2\%$ (`253 Mb`), diploid additive load bounds effective $\mu_{\mathrm{del}} \le 1.383 \times 10^{-9}$ (`F=2`) and $\le 9.186 \times 10^{-9}$ (`L_hat = 0.99`), ruling out $\mu_{\mathrm{del}} = 10^{-8}$ (`rands_82_rules_out_high_deleterious_rate`).
