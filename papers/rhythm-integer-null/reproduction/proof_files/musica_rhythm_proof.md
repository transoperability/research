# Exact Bounded & Refractory Null Inflation Laws and $n$-Simplex Compounding (`arXiv:2502.04464v1` §6–§7)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)

**Primary Source:** Y. Jadoul, T. Tufarelli, C. Coissac, M. Gamba, A. Ravignani, *"Hidden assumptions of integer ratio analyses in bioacoustics and music"*, `arXiv:2502.04464v1` (2025-02-06), §6 Eq. (17)–(24) & §7.
**Lean 4 Formalization:** `proof_files/RhythmRatioNull.lean` (pure `Init`-only Lean 4.35.0, `0 sorryAx`).
**Verifier:** `verification/verify_musica_rhythm_v1.py`.

---

## 1. Boundary Corrections to Jadoul et al. (`2502.04464v1` Eq. (22)–(24))

Let intervals $I_1, I_2 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}[a, b]$ with $c := b/a > 1$ (`r = i_1/(i_1 + i_2)` supported strictly on $[\frac{1}{1+c}, \frac{c}{1+c}]$):
1. **Eq. (22) support typo:** The fourth branch of $P_R(r)$ (`2502.04464v1` Eq. 22) prints `a/(a+b) <= r <= 1`; the exact support boundary is **`b/(a+b) <= r <= 1`**.
2. **Domain bounds on Eq. (23)–(24):** For Roeske et al.'s symmetric `1:1` bins (`on = [4/9, 5/9]`, `off = [2/5, 4/9] \cup [5/9, 3/5]`), Eq. (23) holds iff $c \ge 5/4$ (clamping to `1/2` for $1 < c \le 5/4$, whereas unclamped Eq. (23) turns negative near $c = 1$, e.g. `-2/5` at $c = 11/10$), and Eq. (24) holds iff $c \ge 3/2$ (while for $5/4 < c < 3/2$, true half-off mass equals $\frac{(4c-5)^2}{40(c-1)^2} > 0$).

---

## 2. Theorem 1 — Exact `1:1`, `3:2`, `2:1` False-Positive Inflation Laws

**Theorem 1.** *Under $I \sim \mathrm{Unif}[a, b]$ ($c = b/a > 1$), the Roeske normalized expectation ratio $\Phi_{1:1}(c) := \frac{\hat{w}_{\mathrm{on}} / (1/9)}{\hat{w}_{\mathrm{off}} / (4/45)}$ satisfies exact linear-term cancellation (`20(c-1)^2 - (4c-5)^2 = 4c^2 - 5`, `3(4c-5)^2 - 10(2c-3)^2 = 8c^2 - 15`) yielding:*
$$\Phi_{1:1}(c) = \begin{cases} \infty & 1 < c \le \frac{5}{4}, \\ \frac{4}{5}\left(\frac{20(c-1)^2}{(4c-5)^2} - 1\right) & \frac{5}{4} < c < \frac{3}{2}, \\ \frac{12(4c^2 - 5)}{5(8c^2 - 15)} & c \ge \frac{3}{2}. \end{cases}$$
*In particular, $\Phi_{1:1}(c)$ is strictly decreasing on $(5/4, \infty)$ with universal lower bound $\Phi_{1:1}(c) > \frac{6}{5} = 1.20$ for all $c \ge 3/2$ (`3.20` at $c = 3/2$, `132/85 \approx 1.553` at $c = 2$).*

*Moreover, at small-integer peaks $1:1$, $3:2$, and $2:1$, Poisson-normalized pointwise densities are:*
- $p_R(1/2) = \frac{2(c+1)}{c-1} > 2$ (`6` at $c = 2$, limit `2`).
- $p_R(2/5) = \frac{25(4c^2 - 9)}{72(c-1)^2}$ ($c \ge 3/2$), crossing Poisson baseline `1` at $c > \frac{-72 + \sqrt{13500}}{28} \approx 1.5782$ (`175/72 \approx 2.431` at $c = 2$, limit `25/18`).
- $p_R(1/3) = \frac{9(c^2 - 4)}{8(c-1)^2}$ ($c \ge 2$), crossing `1` iff $c^2 + 16c - 44 > 0$, i.e. $c > 6\sqrt{3} - 8 \approx 2.3923$ (`0` for $c \le 2$, limit `9/8`).

---

## 3. Theorem 2 — Exact Closed-Form Refractory Renewal Processes

**Theorem 2.**
1. *(Refractory Poisson $I = a + \mathrm{Exp}(\lambda)$, $\kappa = \lambda a \ge 0$):* For $r \in (0, 1/2]$, integrating $t = a + u$ ($u \ge 0$) in Jadoul Eq. (11) gives the exact elementary density and CDF:
   $$p_R^{\mathrm{RefExp}(\kappa)}(r) = \left(1 + \frac{\kappa}{r}\right) e^{-\kappa \frac{1 - 2r}{r}}, \qquad P_R^{\mathrm{RefExp}(\kappa)}(r) = r \, e^{-\kappa \frac{1 - 2r}{r}},$$
   with symmetric mirror $r \leftrightarrow 1 - r$ on $[1/2, 1)$ and exact `1:1` inflation $p_R^{\mathrm{RefExp}(\kappa)}(1/2) = 1 + 2\kappa$.
2. *(Gamma Renewal $I \sim \mathrm{Gamma}(k, \theta)$, $k > 0$):* Exact `1:1` peak density equals $p_R^{\mathrm{Gamma}(k)}(1/2) = \frac{\Gamma(2k)}{2^{2k-2}\Gamma(k)^2} = \frac{\Gamma(k + 1/2)}{\frac{\sqrt{\pi}}{2}\Gamma(k)}$, which equals `1` at $k=1$ (Poisson), strictly exceeds `1` for every refractory shape $k > 1$ (`3/2` at $k=2$, `15/8` at $k=3$, growing as $2\sqrt{k/\pi}$), and falls below `1` for bursty $k \in (0, 1)$. $\square$

---

## 4. Theorem 3 — Exponential $n$-Interval Simplex Inflation

**Theorem 3.** *On the $(n-1)$-simplex $x_j = i_j / \sum_{m=1}^n i_m$ of $n$ consecutive i.i.d. intervals, the homogeneous Poisson null yields $\mathrm{Dirichlet}(1^n)$ with constant density $(n-1)!$. Under $I \sim \mathrm{Unif}[a, b]$ ($c = b/a > 1$), the Jacobian $s^{n-1}$ integrated over $s \in [na, nb]$ at the isochronous vertex $(1/n, \dots, 1/n)$ yields exact inflation ratio:*
$$\Psi_{1^n}(c) = \frac{n^{n-1}}{(n-1)!} \cdot \frac{c^n - 1}{(c - 1)^n} \xrightarrow{c \to \infty} \frac{n^{n-1}}{(n-1)!} \sim \frac{e^n}{\sqrt{2\pi n}}.$$
*At $c = 2$, $\Psi_{1^n}(2) = 6,\; 31.5,\; 160,\; \frac{19375}{24} \approx 807.29$ for $n = 2, 3, 4, 5$, compounding exponentially relative to single-pair tests.* $\square$
