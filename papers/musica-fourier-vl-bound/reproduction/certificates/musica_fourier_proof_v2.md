# Proof Certificate v2: Exact Nodal Curve Boundaries and Sharp $L_2$-Evenness Threshold for Fourier–Voice-Leading Equivalence

*(Supersedes `certificates/musica_fourier_proof.md` with exact closed branch time intervals and completeness proof verified on 2026-12-01.)*

## 1. General Half-Plane Sufficiency & $n=3$ Equilateral Nodal Condition
For an ordered $n$-note chord $X$ in normalized reduced-octave coordinates ($O = n$, $O/n = 1$, gaps $d_1, \dots, d_n \ge 0$, $\sum d_j = n$), the fundamental zero-sum strongly-crossing-free (SCF) glide trajectory in $F_n$ is
$$Z_d(t) = \sum_{j=1}^n e^{2\pi i \alpha_j(t)}, \qquad \alpha_j(t) = \sum_{m=1}^{j-1} d_m + t(d_j - 1) \quad (t \in [0, 1]).$$
- **Open Half-Plane Criterion (`halfplane_sum_ne_zero`):** Whenever all vectors at time $t$ satisfy $\langle a, v_j \rangle > 0$ for some $(a,b) \neq (0,0)$, $Z_d(t) \neq 0$, guaranteeing homotopy equivalence when maintained along $t \in [0, 1]$. For $n=3$, this open-half-plane sufficiency first fails at $(3/4, 3/4, 3/2)$ (`12`-TET `(0,3,6)` / `(0,2,7)`), giving $L_2^2(\text{half-plane}) = \frac{3}{8} = 0.375$.
- **Equilateral Zero Condition (`three_equal_norm_sum_zero_iff`):** For $n=3$ unit vectors $v_1, v_2, v_3$, $\sum v_j = 0 \iff 2(v_i \cdot v_j) = -1$ pairwise ($\pm 120^\circ$ separation). Thus $Z_d(t) = 0$ occurs iff instantaneous gaps $u(t) = \alpha_2(t) - \alpha_1(t) = (1-t)d_1 + td_2$ and $v(t) = \alpha_3(t) - \alpha_2(t) = (1-t)d_2 + td_3$ satisfy $u(t), v(t), 3 - u(t) - v(t) \ge 0$ and share common residue $1/3$ or $2/3 \pmod 1$.

## 2. Exact Branch Completeness & Sharp $L_2^2 \ge 2/3$ Threshold (`Gamma_1, Gamma_2, Gamma_3`)
In the sorted fundamental trichord domain $0 \le d_1 \le d_2 \le d_3$, $d_1 + d_2 + d_3 = 3$:
- At interior times $0 < t < 1$, if $v - u = (1-t)(d_2 - d_1) + t(d_3 - d_2) = 0$, then $d_1 = d_2 = d_3 = 1$, which is non-vanishing ($Z_d(t) \neq 0$). Hence $0 \le u < v$ holds strictly at every zero. Integer parts summing to $2$ (residue $1/3$) or $1$ (residue $2/3$) force $(u^*, v^*) \in \{(1/3, 4/3), (2/3, 5/3), (1/3, 7/3)\}$, yielding an **exhaustive** three-branch partition:
- **$\Gamma_1$ ($u^* = 1/3, v^* = 4/3$, $t \in [0, 1/2]$):**
  $$d(t) = \frac{\bigl((3t-1)^2,\ (3t-2)^2,\ 9t^2 - 9t + 4\bigr)}{3D(t)}, \qquad D(t) = 3t^2 - 3t + 1 > 0,$$
  with $(3D)(d_2 - d_1, d_3 - d_2) = (3 - 6t, 3t) \ge 0$ exactly for $t \in [0, 1/2]$ and $d_1 \ge 0$ everywhere. Runs from $(1/3, 4/3, 4/3)$ ($t=0$), touches the nonnegative boundary $(0, 1, 2)$ at $t = 1/3$, and terminates at $(1/3, 1/3, 7/3)$ ($t = 1/2$).
- **$\Gamma_2$ ($u^* = 2/3, v^* = 5/3$, $t \in [2/3, 1]$):**
  $$d(t) = \frac{\bigl((3t-2)(3t-1),\ 9t^2 - 12t + 5,\ 9t^2 - 6t + 2\bigr)}{3D(t)},$$
  where $(3D)(d_2 - d_1, d_3 - d_2) = (3 - 3t, 6t - 3) \ge 0$ forces $t \ge 1/2$ and $d_1 \ge 0$ forces $t \in [2/3, 1]$, running from $(0, 1, 2)$ ($t=2/3$) to $(2/3, 2/3, 5/3)$ ($t=1$).
- **$\Gamma_3$ ($u^* = 1/3, v^* = 7/3$, $t \in \bigl[\frac{3+\sqrt{5}}{6}, 1\bigr]$):**
  $$d(t) = \frac{\bigl(9t^2 - 9t + 1,\ 9t^2 - 15t + 7,\ 9t^2 - 3t + 1\bigr)}{3D(t)},$$
  where $(3D)(d_2 - d_1, d_3 - d_2) = (6 - 6t, 12t - 6) \ge 0$ forces $t \ge 1/2$ and $9t^2 - 9t + 1 \ge 0$ on $[1/2, 1]$ forces $t \ge \frac{3+\sqrt{5}}{6} \approx 0.872678$, running from $(0, \phi^{-2}, 1+\phi)$ ($\phi = \frac{1+\sqrt{5}}{2}$) to $(1/3, 1/3, 7/3)$ at $t=1$.
- At $t=0$ and $t=1$, all three sorted endpoint triples $(1/3, 4/3, 4/3)$, $(2/3, 2/3, 5/3)$, and $(1/3, 1/3, 7/3)$ are included in $\Gamma_1 \cup \Gamma_2 \cup \Gamma_3$.

*(Attribution note per independent audit: Lean 4 proves the denominator-cleared polynomial identities/inequalities `gamma12_sharp_bound` and `gamma3_strict_bound` over rational $t = p/q \in [0, 1]$; closed time-interval intersections and full three-branch completeness rest on the elementary hand proof above.)*

Clearing denominators $t = p/q$, the algebraic identities proved in `gamma12_sharp_bound` and `gamma3_strict_bound` establish:
$$\|d(t) - (1,1,1)\|_2^2 - \frac{2}{3} = \frac{2t(1-t)}{3t^2-3t+1} \ge 0 \quad (\Gamma_1, \Gamma_2), \qquad \frac{2(1+t-t^2)}{3t^2-3t+1} > 0 \quad (\Gamma_3).$$
Hence **$\|d - (1,1,1)\|_2 < \sqrt{6}/3$** (i.e., $L_2^2 < 2/3$, or $12$-semitone squared Euclidean distance $< 32/3$) is the **globally sharpest $L_2$ sufficient ball** for trichord Fourier–voice-leading homotopy equivalence — strictly enlarging the half-plane squared radius $3/8$ by factor **$16/9$ ($+77.8\%$)**, and attained sharply at $18$-TET `(2,8,8)` and `(4,4,10)`.

## 3. Non-Monotonicity Separation & Extension to `12`-TET Tetrachords
- **Non-Monotonicity in Evenness (`radius_improvement_and_nonmonotonicity`):** `12`-TET `(0,1,5)` ($L_2^2 = 9/8 = 1.125$) preserves $w = 0$ ($\min |Z| = \sqrt{2}/2$), whereas `18`-TET `(0,16/3,6)` ($L_2^2 = 19/18 \approx 1.0556$) is **strictly closer to equal division** yet completes a full negative turn $w = -1$. Thus no pure evenness inequality can be both necessary and sufficient.
- **Discrete Census (`verify_musica_fourier_v1.py`):** All $12$ chromatic trichord set classes split into $8$ faithful (`w=0`, including `(0,2,5)`, `(0,1,5)`, `(0,1,6)`) and $4$ breaking (`|w|=1`: `(0,1,2), (0,1,3), (0,1,4), (0,2,4)`). Among $29$ `12`-TET tetrachords ($n=4$), $15$ preserve $w=0$, $3$ wind ($|w|\in\{1,2\}$), and $11$ (including `(0,1,3,6)`, `(0,1,3,7)`, `(0,1,4,9)`) hit exact zeros $Z(t)=0$ mid-flight (`t=0.5`, `t=0.25`).
