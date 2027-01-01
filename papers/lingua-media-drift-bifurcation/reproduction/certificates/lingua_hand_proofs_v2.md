# LINGUA — One-Page Analytical & Algebraic Kernel Certificate v2 (`LINGUA_MEDIA_DRIFT_BIFURCATION`)

- **Re-issued v2 (`2026-11-28 19:38 KST`):** Aligned verbatim with updated `claim_ledger.json` `C1`/`C2` `scope` separation (continuous ODE derivations `REPORTED`; auxiliary cleared-denominator rational cores formalized in pure `Init` Lean 4 with exact `#print axioms` recorded below) + added `x_*(M)` uniqueness, `G(t)` unique crossing, `p=1/2` triple zero, `p < 1/2` branch, and `Brooks–Chodrow–Porter (2024)` reference.

## 1. C1 (`REPORTED`): Exact Comparison of Eq. (12) and Eq. (14) in `arXiv:2606.28318v2`
In Zheng & Porter (`2606.28318v2`, Eq. 12), the stationary opinion $x^*$ satisfies
$$x^* = M \tanh\!\left(\frac{5x^*}{2}\right). \tag{12}$$
Eq. (14) states $x_{\mathrm{eq14}}(M) = \frac{4}{5}\operatorname{acosh}\!\left(\sqrt{\frac{5M}{2}}\right)$ for $M > 0.4$.
Set $s = \sqrt{\frac{5M}{2}} > 1$ (so $M = \frac{2}{5}s^2$) and $a = \operatorname{acosh}(s) > 0$. Then $\cosh a = s$, $\sinh a = \sqrt{s^2 - 1}$, $\tanh a = \frac{\sqrt{s^2-1}}{s}$, and $x_{\mathrm{eq14}} = \frac{4}{5}a$.
Using $\tanh(2a) = \frac{2\tanh a}{1+\tanh^2 a} = \frac{2s\sqrt{s^2-1}}{2s^2-1}$ (with cleared-denominator polynomial reduction `eq14_double_angle_cleared` checked in Lean 4):
$$M \tanh\!\left(\frac{5}{2}x_{\mathrm{eq14}}\right) - x_{\mathrm{eq14}} = \frac{2}{5}s^2 \cdot \frac{2s\sqrt{s^2-1}}{2s^2-1} - \frac{4}{5}\operatorname{acosh}(s) = \frac{4}{5}\left[\frac{s^3\sqrt{s^2-1}}{2s^2-1} - \operatorname{acosh}(s)\right].$$
- **Positive root uniqueness ($x_\star(M)$):** For $M > 0.4$, $F(x) = M\tanh(5x/2) - x$ satisfies $F(0)=0$, $F'(0) = \frac{5M}{2} - 1 > 0$, and $F(M) < 0$. Strict concavity of $\tanh(5x/2)$ on $x > 0$ implies $F(x)/x$ strictly decreases on $x > 0$, yielding a unique positive root $x_\star(M)$.
- **Exact isolated crossing:** Setting $t = 2\operatorname{arcosh}(s) > 0$ ($\cosh t = 2s^2 - 1$) expresses the discrepancy as $G(t)/5$ where $G(t) = \sinh(t) + \tanh(t) - 2t$ and
  $$G'(t) = \frac{(c-1)(c^2 - c - 1)}{c^2} \qquad (c = \cosh t > 1).$$
  Hence $G(0)=0$, $G'(t) < 0$ for $1 < c < \frac{1+\sqrt{5}}{2}$, and $G'(t) > 0$ for $c > \frac{1+\sqrt{5}}{2}$ with $G(t) \to +\infty$, establishing a **unique positive crossing** $s_0 \approx 1.265404$ ($M_0 \approx 0.640498924925$; at $M=1.0$, $x_{\mathrm{eq14}} \approx 0.82537 < x^* \approx 0.98562$, discrepancy $-0.16025$). Beyond $M > 1$, Eq. (12)/(14) are compared strictly as real functions.

## 2. C2 (`REPORTED`): Simultaneous-Zero Manifold and Fold Classification ($\forall \beta > 0$)
For asymmetric media $(+M_+, -M_-)$ with $p_+(x) = (1 + e^{-\beta x})^{-1}$ and $p = p_+(x) \in (0, 1)$, $x = \frac{1}{\beta}\ln\!\left(\frac{p}{1-p}\right)$, $f(x) = f'(x) = 0$ yields the linear system
$$M_+ + M_- = \frac{1}{\beta p(1-p)}, \qquad p M_+ - (1-p)M_- = x = \frac{1}{\beta}\ln\!\left(\frac{p}{1-p}\right).$$
Unique inversion (auxiliary algebraic core `asymmetric_cusp_linear_iff` and fold bound `fold_sum_am_gm_bound` checked in Lean 4) yields for all $\beta > 0$:
$$M_+(p) = \frac{1}{\beta p} + \frac{1}{\beta}\ln\!\left(\frac{p}{1-p}\right), \qquad M_-(p) = \frac{1}{\beta(1-p)} - \frac{1}{\beta}\ln\!\left(\frac{p}{1-p}\right).$$
Along this locus $f''(x) = \frac{\beta(1-2p)}{4}$ and $\frac{\partial f}{\partial M_-} = -\frac{1-p}{4} \neq 0$, giving a transverse saddle-node for $p \neq \frac{1}{2}$ and a degenerate cusp ($f''(0)=0, f'''(0)=-\frac{\beta^2}{8}<0$) at $p = \frac{1}{2}$ ($M_+=M_-=2/\beta$), with necessary sum bound $M_+ + M_- \ge \frac{4}{\beta}$. At $\beta=5, M_+=1$, the unit-opinion branch $p < \frac{1}{2}$ gives $p \approx 0.14816941$ and $M_{-,\mathrm{crit}} = 0.58459475$ (whereas $p \approx 0.98168121$ yields $M_- \approx 10.121484 > 1$).

## 3. C3 (`FORMALIZED`): Linearized 2-Block SBM Splitting Threshold & Pure `Init` Lean 4 Axioms
Inside $|x_1 - x_2| < \epsilon = 0.4$ (uniform symmetric peer sampling limit $\rho = p_{\mathrm{out}}/(p_{\mathrm{in}}+p_{\mathrm{out}})$; see Brooks–Chodrow–Porter, *SIADS* 2024, `doi:10.1137/22M1527258`), linearizing around $0$ yields anti-symmetric eigenvalue $\lambda(p_M,\rho,M) = -(1-p_M)\rho + \frac{1}{4}p_M(\frac{5M}{2}-1)$ and critical split threshold $M_{\mathrm{split}}(p_M,\rho) = 0.4 + 1.6\frac{1-p_M}{p_M}\rho$.

**Pure `Init` Lean 4 Kernel Axiom Log (`proof_files/LinguaMediaDrift.lean`, `0 sorryAx`):**
- `'LinguaMediaDrift.sbm_split_threshold_iff' depends on axioms: [propext, Classical.choice, Quot.sound]` (`C3`)
- `'LinguaMediaDrift.sbm_split_supercritical_pos' depends on axioms: [propext, Quot.sound]` (`C3`)
- `'LinguaMediaDrift.asymmetric_cusp_linear_iff' depends on axioms: [propext, Quot.sound]` (auxiliary `C2` core)
- `'LinguaMediaDrift.fold_sum_am_gm_bound' depends on axioms: [propext, Quot.sound]` (auxiliary `C2` core)
- `'LinguaMediaDrift.eq14_double_angle_cleared' depends on axioms: [propext]` (auxiliary `C1` identity)

- *Source provenance:* Zheng & Porter, `arXiv:2606.28318v2` (revised 18 November 2026).
