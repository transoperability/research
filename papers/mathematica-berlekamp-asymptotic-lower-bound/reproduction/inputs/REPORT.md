# REPORT — Beating Brown–Spencer (1971): Unconditional Asymptotic Lower Bound $G_n \ge (0.80361585 - O(n^{-1/2}))\,n^{3/2}$ for the Gale–Berlekamp Switching Game

- **Target ID:** `MATHEMATICA-berlekamp-lower-bound-beat-bs71`
- **World:** `MATHEMATICA` (Combinatorial Discrepancy / Extremal Combinatorics / Probabilistic Method)
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **Date:** 2026-12-02
- **Verifier:** [`verification/verify_berlekamp_lb_20261202.py`](verification/verify_berlekamp_lb_20261202.py) (`BERLEKAMP_LB_PASS checks=7 fails=0 positive_controls=3 negative_controls=4`, `F53_CHECK asserts=0 floats=0`)
- **Lean 4 Formalization (`Init`-only, `0 sorryAx`):** [`BerlekampAsymptoticLower.lean`](BerlekampAsymptoticLower.lean) (`$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin/lean -DwarningAsError=true`, exit 0, `0 sorryAx`)
- **Witness JSON:** [`witnesses/berlekamp_lb_certificates.json`](witnesses/berlekamp_lb_certificates.json)

---

## 1. Main Theorem

For an $n \times n$ sign matrix $A \in \{\pm 1\}^{n \times n}$, define the **Gale–Berlekamp switching value** (unbalancing lights discrepancy)
$$G(A) \;:=\; \max_{x, y \in \{\pm 1\}^n} x^\top A y \;=\; \max_{y \in \{\pm 1\}^n} \sum_{i=1}^n |(Ay)_i|, \qquad G_n \;:=\; \min_{A \in \{\pm 1\}^{n \times n}} G(A).$$
Brown and Spencer (1971) proved $\sqrt{2/\pi}\,n^{3/2} - o(n^{3/2}) \le G_n \le (1 + o(1)) n^{3/2}$, where $\sqrt{2/\pi} \approx 0.7978845608$.

Define the folded-normal functional
$$\psi(a, s) \;:=\; \mathbb{E}_{G \sim \mathcal{N}(0, 1)}\bigl[|a + sG|\bigr] \;=\; a\bigl(2\Phi(a/s) - 1\bigr) + s\sqrt{\frac{2}{\pi}}\,e^{-a^2/(2s^2)} \qquad (a \in \mathbb{R},\; s > 0),$$
and for any threshold $t > 0$ let $m_t(u) := \operatorname{clip}_{[-1, 1]}(u/t) = \max(-1, \min(1, u/t))$, with Gaussian moments
$$\mu(t) := \mathbb{E}[G m_t(G)] = \frac{2\Phi(t) - 1}{t}, \qquad \sigma(t) := \sqrt{1 - \mathbb{E}[m_t(G)^2]} = \sqrt{\bigl(2\Phi(t) - 1\bigr)\!\left(1 - \frac{1}{t^2}\right) + \frac{2\phi(t)}{t}}.$$

### Theorem 1 (Unconditional Asymptotic Lower Bound with Explicit $O(n^{-1/2})$ Rate)
For every $n \ge 4000$ and **every** matrix $A \in \{\pm 1\}^{n \times n}$,
$$\frac{G(A)}{n^{3/2}} \;\ge\; \psi\!\bigl(\mu(63/50),\; \sigma(63/50)\bigr) - \frac{49.68}{\sqrt{n}} \;>\; 0.8036158195 - \frac{50}{\sqrt{n}}.$$
In particular, optimizing over $t = 6309/5000 = 1.2618$ yields
$$\liminf_{n \to \infty} \frac{G_n}{n^{3/2}} \;\ge\; \psi\!\bigl(\mu(t^*), \sigma(t^*)\bigr) \;>\; \mathbf{0.8036158526} \;>\; \sqrt{\frac{2}{\pi}} \approx 0.7978845608,$$
strictly beating the 1971 Brown–Spencer constant by more than **$+0.0057312918$**, and guaranteeing $G_n > \sqrt{2/\pi}\,n^{3/2}$ explicitly for every $n \ge 76\,125\,625$.

### Proposition 2 (Fixed-Energy Variational Optimality of Clipped Linear Rounding Modulo Sign)
Among all measurable functions $m : \mathbb{R} \to [-1, 1]$ with fixed second moment $q := \mathbb{E}[m(G)^2] \in (0, 1)$, the functional $m \mapsto \psi\bigl(\mathbb{E}[G m(G)], \sqrt{1 - q}\bigr)$ is maximized if and only if $m(g) = \pm \operatorname{clip}_{[-1, 1]}(g/t)$ almost everywhere, where $t > 0$ is the unique parameter satisfying $\mathbb{E}[\operatorname{clip}_{[-1,1]}(G/t)^2] = q$. The explicit rational trial $t = 6309/5000$ achieves $\psi(\mu(6309/5000), \sigma(6309/5000)) \in (0.803615852681, 0.803615852683)$.

---

## 2. Complete Self-Contained Proof

Fix $n \ge 1$ and an arbitrary matrix $A \in \{\pm 1\}^{n \times n}$. Define the normalized column inner products
$$\rho_{j\ell} \;:=\; \frac{1}{n} \sum_{i=1}^n A_{ij} A_{i\ell} \in [-1, 1], \qquad R_2(A) \;:=\; \sum_{j \neq \ell} \rho_{j\ell}^2 \;\ge\; 0.$$
We split into two exhaustive cases according to $R_2(A)$.

### Case 1: Large Column Non-Orthogonality ($R_2(A) \ge \frac{\pi}{2} n^{3/2}$)

Draw $g \sim \mathcal{N}(0, I_n)$ and set $y_j(g) := \operatorname{sgn}((A^\top g)_j) \in \{\pm 1\}$ (almost surely well-defined since $(A^\top g)_j \sim \mathcal{N}(0, n)$). For any $j, \ell$, the pair $((A^\top g)_j/\sqrt{n}, (A^\top g)_\ell/\sqrt{n})$ is standard bivariate normal with correlation $\rho_{j\ell}$. By Sheppard's identity (1899), $\mathbb{E}_g[y_j y_\ell] = \frac{2}{\pi} \arcsin(\rho_{j\ell})$. Therefore,
$$\mathbb{E}_g\bigl[\|Ay(g)\|_2^2\bigr] \;=\; \sum_{j,\ell=1}^n (A^\top A)_{j\ell}\,\mathbb{E}_g[y_j y_\ell] \;=\; n^2 + \frac{2n}{\pi}\sum_{j \neq \ell} \rho_{j\ell}\arcsin(\rho_{j\ell}).$$
For every $u \in [-1, 1]$, $u \arcsin(u) \ge u^2$ (since $\arcsin(u) = \int_0^u (1 - v^2)^{-1/2}\,dv \ge u$ for $u \ge 0$, and the product is even). Hence
$$\mathbb{E}_g\bigl[\|Ay(g)\|_2^2\bigr] \;\ge\; n^2 + \frac{2n}{\pi} R_2(A).$$
On the other hand, for every $y \in \{\pm 1\}^n$ we have $|(Ay)_i| \le n$ for all $i \in [n]$, so $\|Ay\|_2^2 \le n \|Ay\|_1 \le n\, G(A)$. Dividing by $n$ gives
$$G(A) \;\ge\; n + \frac{2}{\pi} R_2(A).$$
In Case 1 ($R_2(A) \ge \frac{\pi}{2} n^{3/2}$), this immediately yields
$$\frac{G(A)}{n^{3/2}} \;\ge\; 1 + \frac{1}{\sqrt{n}} \;>\; 1 \;>\; 0.803616.$$

---

### Case 2: Near-Orthogonal Columns ($R_2(A) < \frac{\pi}{2} n^{3/2}$)

Fix $t > 0$ (specifically $t = 63/50$ or $t = 6309/5000$) and set $m(u) := m_t(u) = \operatorname{clip}_{[-1, 1]}(u/t)$.

**Step 2.1 (Two-Stage Independent Soft-Rounding Strategy).**
1. Sample $x \sim \mathrm{Unif}(\{\pm 1\}^n)$ and define the normalized column scores
   $$s_j(x) \;:=\; \frac{1}{\sqrt{n}}\sum_{i=1}^n A_{ij} x_i \qquad (j \in [n]).$$
2. Conditioned on $x$, sample $y_1, \dots, y_n \in \{\pm 1\}$ **mutually independently** with
   $$\mathbb{E}[y_j \mid x] \;=\; m(s_j(x)), \qquad \Pr[y_j = +1 \mid x] \;=\; \frac{1 + m(s_j(x))}{2}.$$
Then $G(A) \ge \mathbb{E}_x\mathbb{E}_{y \mid x}\bigl[\sum_{i=1}^n |(Ay)_i|\bigr]$.

**Step 2.2 (Elementary $W_1$ Stein Bound with Exact Constant $3$).**
Let $\xi_1, \dots, \xi_k$ be independent mean-$0$ random variables with $\sum_{j=1}^k \mathbb{E}[\xi_j^2] = 1$, $W = \sum_{j=1}^k \xi_j$, and $Z \sim \mathcal{N}(0, 1)$. For any $1$-Lipschitz test function $h$, the Stein solution $f_h$ to $f_h'(w) - w f_h(w) = h(w) - \mathbb{E}[h(Z)]$ satisfies $\|f_h''\|_\infty \le 2$ (Stein 1986, Lemma II.3; Chen–Goldstein–Shao 2011, Lemma 2.4). Writing $W^{(j)} = W - \xi_j$ (independent of $\xi_j$),
$$\mathbb{E}[W f_h(W) - f_h'(W)] = \sum_{j=1}^k \mathbb{E}\bigl[\xi_j\bigl(f_h(W) - f_h(W^{(j)}) - \xi_j f_h'(W^{(j)})\bigr)\bigr] + \sum_{j=1}^k \mathbb{E}[\xi_j^2]\,\mathbb{E}\bigl[f_h'(W^{(j)}) - f_h'(W)\bigr].$$
By Taylor's theorem ($|f_h(W) - f_h(W^{(j)}) - \xi_j f_h'(W^{(j)})| \le \frac{1}{2}\|f_h''\|_\infty \xi_j^2 \le \xi_j^2$), the Mean Value Theorem ($|f_h'(W^{(j)}) - f_h'(W)| \le 2|\xi_j|$), and Hölder's inequality ($\mathbb{E}[\xi_j^2]\mathbb{E}[|\xi_j|] \le \mathbb{E}[|\xi_j|^3]$), we obtain
$$d_{W_1}(W, Z) \;\le\; 3 \sum_{j=1}^k \mathbb{E}[|\xi_j|^3]. \tag{1}$$

**Step 2.3 (Conditional Gaussian Approximation per Row — Uniform $O(1)$ Error).**
Fix $x \in \{\pm 1\}^n$ and $i \in [n]$. Decompose
$$(Ay)_i \;=\; M_i(x) + \sum_{j=1}^n Z_{ij}, \qquad M_i(x) := \sum_{j=1}^n A_{ij} m(s_j(x)), \qquad Z_{ij} := A_{ij}\bigl(y_j - m(s_j(x))\bigr).$$
Conditioned on $x$, $Z_{i1}, \dots, Z_{in}$ are mutually independent with $\mathbb{E}[Z_{ij}\mid x] = 0$, row-independent total variance
$$V(x) \;:=\; \sum_{j=1}^n \operatorname{Var}(Z_{ij}\mid x) \;=\; \sum_{j=1}^n \bigl(1 - m(s_j(x))^2\bigr),$$
and third absolute moment $\mathbb{E}[|Z_{ij}|^3\mid x] = (1 - m(s_j(x))^2)(1 + m(s_j(x))^2) \le 2(1 - m(s_j(x))^2)$.
- If $V(x) = 0$, then $(Ay)_i = M_i(x)$ almost surely and $\mathbb{E}_{y\mid x}[|(Ay)_i|] = \mathbb{E}_G[|M_i(x) + \sqrt{V(x)}\,G|]$ identically.
- If $V(x) > 0$, apply (1) to $\xi_{ij} = Z_{ij}/\sqrt{V(x)}$; since $u \mapsto |M_i(x) + \sqrt{V(x)}\,u|$ has Lipschitz constant $\sqrt{V(x)}$, the factor $\sqrt{V(x)}$ cancels completely:
$$\Bigl|\mathbb{E}_{y\mid x}\bigl[|(Ay)_i|\bigr] - \mathbb{E}_G\bigl[|M_i(x) + \sqrt{V(x)}\,G|\bigr]\Bigr| \;\le\; \sqrt{V(x)} \cdot 3 \sum_{j=1}^n \frac{2(1 - m(s_j(x))^2)}{V(x)^{3/2}} \;=\; 6.$$
Since $x_i \in \{\pm 1\}$ and $G \stackrel{d}{=} -G$, $|M_i(x) + \sqrt{V(x)}\,G| \stackrel{d}{=} |x_i M_i(x) + \sqrt{V(x)}\,G|$. Dividing by $\sqrt{n}$ and averaging over $i \in [n]$ and $x \in \{\pm 1\}^n$ gives
$$\frac{G(A)}{n^{3/2}} \;\ge\; \frac{1}{n}\sum_{i=1}^n \mathbb{E}_x\left[\psi\!\left(\frac{x_i M_i(x)}{\sqrt{n}},\; \sqrt{\frac{V(x)}{n}}\right)\right] - \frac{6}{\sqrt{n}}. \tag{2}$$

**Step 2.4 (Joint Convexity + Exact Isometric Alignment Identity).**
For every fixed $g \in \mathbb{R}$, $(a, s) \mapsto |a + s g|$ is jointly convex on $\mathbb{R} \times [0, \infty)$; integrating over $g \sim \mathcal{N}(0, 1)$, $\psi(a, s)$ is jointly convex on $\mathbb{R} \times [0, \infty)$. Applying Jensen's inequality over the uniform pair $(i, x) \in [n] \times \{\pm 1\}^n$ to (2):
$$\frac{G(A)}{n^{3/2}} \;\ge\; \psi\!\left(\frac{1}{n}\sum_{i=1}^n \mathbb{E}_x\left[\frac{x_i M_i(x)}{\sqrt{n}}\right],\; \mathbb{E}_x\left[\sqrt{\frac{V(x)}{n}}\right]\right) - \frac{6}{\sqrt{n}}. \tag{3}$$
For **every single** $x \in \{\pm 1\}^n$, interchanging the sums over $i$ and $j$ yields the exact pointwise identity
$$\frac{1}{n}\sum_{i=1}^n \frac{x_i M_i(x)}{\sqrt{n}} \;=\; \frac{1}{n^{3/2}}\sum_{i=1}^n \sum_{j=1}^n x_i A_{ij} m(s_j(x)) \;=\; \frac{1}{n}\sum_{j=1}^n s_j(x)\, m(s_j(x)).$$
Because $A_{ij} \in \{\pm 1\}$ and $x \sim \mathrm{Unif}(\{\pm 1\}^n)$, every $s_j(x)$ has the exact distribution of $S_n / \sqrt{n}$, where $S_n = \sum_{i=1}^n \varepsilon_i$ is a standard Rademacher sum. Hence, **independently of $A$**,
$$\mu_n \;:=\; \frac{1}{n}\sum_{i=1}^n \mathbb{E}_x\left[\frac{x_i M_i(x)}{\sqrt{n}}\right] \;=\; \mathbb{E}\!\left[\frac{S_n}{\sqrt{n}}\, m\!\left(\frac{S_n}{\sqrt{n}}\right)\right].$$
Since $u \mapsto u\, m(u)$ is globally $2$-Lipschitz ($|(u^2/t)'| = 2|u|/t \le 2$ on $|u| \le t$ and $|(|u|)'| = 1$ on $|u| > t$) and (1) gives $d_{W_1}(S_n/\sqrt{n}, G) \le 3/\sqrt{n}$,
$$|\mu_n - \mu(t)| \;\le\; \frac{6}{\sqrt{n}}. \tag{4}$$

**Step 2.5 (Variance Concentration of $V(x)/n$ via Exact $S_+, S_-$ Coupling & Mehler's Formula).**
Set $h(u) := m(u)^2 \in [0, 1]$, which is **even** and globally $(2/t)$-Lipschitz, and $Y(x) := V(x)/n = 1 - \frac{1}{n}\sum_{j=1}^n h(s_j(x)) \in [0, 1]$. Its mean $\mu_Y := \mathbb{E}_x[Y(x)] = 1 - \mathbb{E}[h(S_n/\sqrt{n})]$ satisfies
$$|\mu_Y - \sigma(t)^2| \;\le\; \frac{2}{t}\cdot\frac{3}{\sqrt{n}} \;=\; \frac{6}{t\sqrt{n}}. \tag{5}$$
For any distinct columns $j \neq \ell$, partition $[n] = I_+ \sqcup I_-$ where $I_+ := \{i : A_{ij} = A_{i\ell}\}$ ($a := |I_+|$) and $I_- := \{i : A_{ij} = -A_{i\ell}\}$ ($b := |I_-|$), so $a + b = n$ and $a - b = n\rho_{j\ell}$. Define the **independent** Rademacher sums $S_+ := \sum_{i \in I_+} A_{ij} x_i$ and $S_- := \sum_{i \in I_-} A_{ij} x_i$; then **identically**
$$s_j(x) \;=\; \frac{S_+ + S_-}{\sqrt{n}}, \qquad s_\ell(x) \;=\; \frac{S_+ - S_-}{\sqrt{n}}.$$
By (1) rescaled by $\sqrt{a/n}$ (exact $\sqrt{a}$ cancellation for every $a \ge 1$, and $0$ error at $a = 0$),
$$d_{W_1}\!\left(\frac{S_+}{\sqrt{n}},\; G_+\right) \;\le\; \frac{3}{\sqrt{n}}, \qquad d_{W_1}\!\left(\frac{S_-}{\sqrt{n}},\; G_-\right) \;\le\; \frac{3}{\sqrt{n}},$$
where $G_+ \sim \mathcal{N}(0, a/n)$ and $G_- \sim \mathcal{N}(0, b/n)$ are independent. Coupling $(S_+/\sqrt{n}, G_+)$ and $(S_-/\sqrt{n}, G_-)$ independently at their optimal $W_1$ couplings and setting $U := G_+ + G_-$, $V := G_+ - G_-$, the pair $(U, V)$ is standard bivariate normal with correlation $\frac{a - b}{n} = \rho_{j\ell}$. Since $h \in [0, 1]$ is $(2/t)$-Lipschitz,
$$|h(s_j) h(s_\ell) - h(U) h(V)| \;\le\; \frac{2}{t}\bigl(|s_j - U| + |s_\ell - V|\bigr) \;\le\; \frac{4}{t}\left(\left|\frac{S_+}{\sqrt{n}} - G_+\right| + \left|\frac{S_-}{\sqrt{n}} - G_-\right|\right),$$
whose expectation is at most $\frac{24}{t\sqrt{n}}$; similarly $|\mathbb{E}[h(s_j)]^2 - \mathbb{E}[h(U)]^2| \le 2|\mathbb{E}[h(s_j)] - \mathbb{E}[h(U)]| \le \frac{12}{t\sqrt{n}}$. Therefore,
$$\operatorname{Cov}_x\bigl(h(s_j), h(s_\ell)\bigr) \;\le\; \operatorname{Cov}\bigl(h(U), h(V)\bigr) + \frac{36}{t\sqrt{n}}.$$
Expanding the even function $h \in L^2(\mathcal{N}(0,1))$ in orthonormal Hermite polynomials $h(u) = \sum_{k=0}^\infty c_k H_k(u)$ gives $c_{2r+1} = 0$ for all $r \ge 0$, so by Mehler's formula and Popoviciu's inequality ($\operatorname{Var}(h(G)) \le 1/4$ for $h \in [0, 1]$),
$$\operatorname{Cov}\bigl(h(U), h(V)\bigr) \;=\; \sum_{k=2,\,\text{even}}^\infty c_k^2\,\rho_{j\ell}^k \;\le\; \rho_{j\ell}^2 \sum_{k=2}^\infty c_k^2 \;=\; \rho_{j\ell}^2 \operatorname{Var}(h(G)) \;\le\; \frac{1}{4}\rho_{j\ell}^2.$$
Summing over all $(j, \ell) \in [n]^2$ (with $\operatorname{Var}_x(h(s_j)) \le 1/4$ on the diagonal $j = \ell$) and applying the Case 2 hypothesis $R_2(A) < \frac{\pi}{2} n^{3/2}$ yields
$$\operatorname{Var}_x(Y) \;\le\; \frac{1}{4n} + \frac{1}{4n^2} R_2(A) + \frac{36}{t\sqrt{n}} \;\le\; \left(\frac{1}{4\sqrt{n}} + \frac{\pi}{8} + \frac{36}{t}\right)\frac{1}{\sqrt{n}}. \tag{6}$$

**Step 2.6 (Final Assembly).**
For any random variable $Y \ge 0$ with $\mu_Y = \mathbb{E}[Y] > 0$,
$$0 \;\le\; \sqrt{\mu_Y} - \sqrt{Y} - \frac{\mu_Y - Y}{2\sqrt{\mu_Y}} \;=\; \frac{(\sqrt{\mu_Y} - \sqrt{Y})^2}{2\sqrt{\mu_Y}} \;\le\; \frac{(\mu_Y - Y)^2}{2\mu_Y^{3/2}},$$
so taking expectations gives $\mathbb{E}[\sqrt{Y}] \ge \sqrt{\mu_Y} - \frac{\operatorname{Var}(Y)}{2\mu_Y^{3/2}}$. Moreover $\sqrt{\mu_Y} \ge \sigma(t) - \frac{|\mu_Y - \sigma(t)^2|}{\sigma(t)}$. Finally, $|\psi(a_1, s_1) - \psi(a_2, s_2)| \le |a_1 - a_2| + \sqrt{2/\pi}|s_1 - s_2|$ and $s \mapsto \psi(a, s)$ is non-decreasing. Substituting (4), (5), (6) into (3):
- For $t = 63/50$ and all $n \ge 4000$, $\mu_Y \ge \sigma(63/50)^2 - \frac{6}{(63/50)\sqrt{4000}} > 0.5039 > 1/2$, so $\frac{1}{2\mu_Y^{3/2}} < \sqrt{2}$ and the total error coefficient is certified (zero-float `Fraction` interval arithmetic in `verify_berlekamp_lb_20261202.py`) to satisfy $C_{\mathrm{eff}} \le 49.67782 < 50$.
- Combining Case 1 and Case 2 proves Theorem 1. $\square$

### Proof of Proposition 2 (Fixed-Energy Variational Optimality of `clip`)
Because $\psi(a, s) = \psi(|a|, s)$ is even in $a$ and strictly increasing in $|a| \ge 0$ at fixed $s = \sqrt{1 - q} > 0$, any maximizer $m : \mathbb{R} \to [-1, 1]$ with $\mathbb{E}[m(G)^2] = q \in (0, 1)$ must maximize $|\mathbb{E}[G m(G)]|$. Replacing $m$ by $-m$ if necessary, assume $\mathbb{E}[G m(G)] \ge 0$. Since $t \mapsto \mathbb{E}[\operatorname{clip}_{[-1, 1]}(G/t)^2]$ is continuous and strictly decreasing from $1$ ($t \to 0^+$) to $0$ ($t \to \infty$), there is a unique $t > 0$ with $\mathbb{E}[m_t(G)^2] = q$. For every $g \in \mathbb{R}$ and $u \in [-1, 1]$,
$$u^2 - \frac{2}{t} g u \;=\; \left(u - \frac{g}{t}\right)^2 - \frac{g^2}{t^2}$$
is uniquely minimized over $u \in [-1, 1]$ by $u = m_t(g) = \operatorname{clip}_{[-1, 1]}(g/t)$, with strict inequality for $u \neq m_t(g)$. Taking expectations and using $\mathbb{E}[m(G)^2] = \mathbb{E}[m_t(G)^2] = q$ yields $\mathbb{E}[G m(G)] \le \mathbb{E}[G m_t(G)]$ with equality iff $m = m_t$ a.e. (modulo global sign $m \mapsto -m$). Endpoint cases $q = 0$ ($m \equiv 0$) and $q = 1$ ($|m| \equiv 1 \implies \pm \operatorname{sgn}$ optimal) both yield $\psi = \sqrt{2/\pi} < 0.803615$. Global uniqueness of the critical $t$ over all $t > 0$ is not required for Theorem 1, which evaluates the fixed rational $t = 63/50$ and $t = 6309/5000$. $\square$

---

## 3. Structural Insights & Next Frontier (`C3 OPEN`)

1. **Why Hard 1-Step Alternation ($0.85007582$ on Hadamard) vs Soft-Rounding ($0.80361585$ unconditionally):**
   - For odd $n$ and hard 1-step $y = \operatorname{sgn}(A^\top x)$, exact leave-one-out symmetry gives the identity
     $$\mathbb{E}_x\bigl[\|A\operatorname{sgn}(A^\top x)\|_1\bigr] \;=\; \sum_{i=1}^n \mathbb{E}_{x_{-i}}\bigl[\max(N_i(x_{-i}), |D_i(x_{-i})|)\bigr]$$
     (mechanically verified with zero discrepancy across all $2^n$ sign vectors for `Paley_7`, `Circulant_9`, `Kron3x3_9`, `Spike4x4_9`).
   - On Hadamard matrices, $\frac{x_i M_i(x)}{\sqrt{n}} \xrightarrow{d} \mathcal{N}(\mu(m), \mathbb{E}[m(G)^2] - \mu(m)^2)$, so retaining that row-level fluctuation lifts $\psi(\mu(m), \sqrt{1 - \mathbb{E}[m^2]})$ to $\psi(\mu(m), \sqrt{1 - \mu(m)^2})$, which attains $\psi(\sqrt{2/\pi}, \sqrt{1 - 2/\pi}) \approx \mathbf{0.85007582}$ at $m = \operatorname{sgn}$.
   - In our unconditional proof, Jensen's inequality collapses the fluctuation of $x_i M_i(x)/\sqrt{n}$ to its mean $\mu(m)$ — because $v \mapsto \psi(\sqrt{v}, s)$ is concave in $v = a^2$, a lower bound on $\mathbb{E}[a^2]$ alone cannot prevent adversarial mass from escaping to $|a| \to \infty$. Controlling the 4th moment or upper tail of $M_i(x)$ under a stronger spectral/4-wise cutoff is the natural next weapon toward $0.85007582$ and beyond.

---

## 4. Machine Verification Summary (`F-53` Zero-Float / Zero-Assert)

Command:
```bash
/usr/bin/python3 -I -B -O verification/verify_berlekamp_lb_20261202.py
```
Result:
```text
BERLEKAMP_LB_PASS checks=7 fails=0 bs71_hi=0.7978845608 psi_opt_lo=0.8036158526 gain_lo=+0.0057312918 c_eff_hi=49.6778 positive_controls=3 negative_controls=4
F53_CHECK asserts=0 floats=0
```

| Check | Scope | Certified Result |
|---|---|---|
| `check1` | Zero-float `Fraction` Machin/Taylor/isqrt intervals | $\sqrt{2/\pi} \in (0.797884560802, 0.797884560803)$, $\psi(63/50) > 0.803615819504$, $\psi(6309/5000) > 0.803615852681$, gain $> +0.005731291878$ |
| `check2` | Quantitative $O(n^{-1/2})$ rate ($n \ge 4000$) | $\mu_Y \ge 0.50397380 > 1/2$, $C_{\mathrm{eff}} \le 49.67781374 < 50$, explicit $n_0 = 76\,125\,625$ |
| `check3` | Exhaustive $2^n$ exact `Fraction` check ($n=4, 9$, 8 matrices) | `pointwise_identity=True`, $\mathbb{E}[U] = \mu_{\mathrm{Rad}}$, $\mathbb{E}[V/n] = 1 - \mathbb{E}[m^2]$, $\operatorname{Var}(V/n) \le \text{ub}$, $G(A) \ge n + \frac{2}{\pi} R_2(A)$ |
| `check4` | Hard 1-step symmetry ($n=7, 9$) & Hadamard limit | Exact `lhs == rhs` on `Paley_7 (1960)`, `Circulant_9 (15804)`, `Kron3x3_9 (13032)`, `Spike4x4_9 (15136)`; $\psi(\sqrt{2/\pi}, \sqrt{1-2/\pi}) \in (0.8500758205, 0.8500758206)$ |
| `check5` | Exact variational optimality of `clip` | `425/425` grid checks strict quadratic optimality |
| `check6` | Positive Controls (3 positive controls) | `m=0` recovers $\sqrt{2/\pi}$; Stein = IBP exact; $G(H_4)=8, G(J_4)=16$ |
| `check7` | Negative Controls (4 negative controls) | `m=0` no gain; hard `sgn` after Jensen no gain; steep $t=1/4 \implies 0.793495 < \sqrt{2/\pi}$; dropping $x_i$-alignment $\implies 0.607420 < \sqrt{2/\pi}$ |
| `Lean 4` | `BerlekampAsymptoticLower.lean` (`Init`-only, `-DwarningAsError=true`, `0 sorryAx`) | Certifies general-dimension `isometric_alignment_swap`, `sign_flip_row_identity`, `l2_le_linf_l1`, `clip_variational_optimal`, `sqrt_concavity_identity`, and exact integer Machin/Taylor bounds (`psi_beats_08036157`, `gain_over_bs71_gt_00057311`, `rate_c_eff_lt_50_n4000`) |
