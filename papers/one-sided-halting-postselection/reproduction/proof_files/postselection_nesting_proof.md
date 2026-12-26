# Sampled Halting-Postselection Oracle Hierarchy & Section 4 Side-Channel Collapse (`arXiv:2611.20517v2` §6.1)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**Status:** **SKETCHED** (unverified sampled-machine semantics; aligned with `mapping_math_postselection.md` where `C2=SKETCHED` and Appendix A.3 of `paper/main.tex`). Theorems 1--3 below are proof sketches, not kernel-verified classifications.
**Primary Source:** S. Farhat & F. Didehvar, *"What Can Postselection on Halting Decide?"*, `arXiv:2611.20517v2` (2026-11-21), §6.1 Open Questions (`Sampled oracles`).
**Lean 4 Formalization:** `proof_files/PostselectionNesting.lean` (pure `Init`-only Lean 4.35.0, `0 sorryAx`).
**Witness Verifier:** `verification/verify_postselection_v1.py` (exact `fractions.Fraction`, `0` floats in proofs).

---

## 1. Model Definition (§6.1 Sampled Oracles)

Let $(M_k, M_{k-1}, \dots, M_1)$ be a depth-$k$ hierarchy of probabilistic Turing machines where $M_1$ has no oracle (Definition 3.1), and for each $j \in \{2, \dots, k\}$, $M_j$ is equipped with a **sampled oracle** $\mathcal{O}_{M_{j-1}}$ such that on query $y$, provided $P_{\mathrm{halt}}^{M_{j-1}}(y) > 0$, $\mathcal{O}_{M_{j-1}}(y)$ returns an independent sample $b \in \{0, 1\}$ with conditional probability
$$q_{M_{j-1}}(y) := \frac{p_1^{M_{j-1}}(y)}{P_{\mathrm{halt}}^{M_{j-1}}(y)}, \qquad P_{\mathrm{halt}}^{M_{j-1}}(y) = p_0^{M_{j-1}}(y) + p_1^{M_{j-1}}(y) > 0.$$
Every query draws fresh randomness even when $y$ is repeated, and returns in one oracle step without diverging. Under Theorem 4.7, single-level `(H_\rho, C_\eta)` is governed by
$$n(\rho, \eta) := \max\left\{ j \ge 0 : \rho \left(\frac{\tfrac12 + \eta}{\tfrac12 - \eta}\right)^j \le 1 \right\}.$$

---

## 2. Theorem 1 (SKETCHED) — Unrestricted Depth-$k$ Arithmetic Upper Bound ($\Delta_{k+1}^0$)

**Theorem 1 (SKETCHED).** *Let $(M_k, \dots, M_1)$ be any depth-$k$ sampled-oracle stack in which every machine satisfies `(H0)` ($P_{\mathrm{halt}}^{M_j}(y) > 0$ on all inputs) and $M_k$ satisfies strict conditional majority `(C0)` ($p_1^{M_k}(x) \ne p_0^{M_k}(x)$ on all inputs). Then the language decided by $(M_k, \dots, M_1)$ lies in $\Delta_{k+1}^0$ (`\le_T \mathbf{0}^{(k)}`), even if outer machines inspect arbitrary side-channel biases in $q_{M_j}(y)$.*

**Proof sketch.** We show by induction on $j = 1, \dots, k$ that $y \mapsto q_{M_j}(y)$ is uniformly $\mathbf{0}^{(j)}$-computable as a real number (an effective oracle $\mathbf{0}^{(j)}$ computes a rational within $2^{-t}$ of $q_{M_j}(y)$):
- *Base ($j=1$):* $M_1$ has no oracle, so $p_b^{M_1}(y) = \lim_{s \to \infty} p_{b,s}^{M_1}(y)$ are $\mathbf{0}$-left-c.e. reals in $[0,1]$ (`Theorem 3.2`). Since $P_{\mathrm{halt}}^{M_1}(y) > 0$, $\mathbf{0}'$ decides $P_{s}^{M_1}(y) > 0$ at some finite $s_0$, obtaining a lower bound $\delta_1 > 0$, and approximates $p_0^{M_1}(y), p_1^{M_1}(y)$ to arbitrary rational error using left-c.e. cut queries to $\mathbf{0}'$. Thus $q_{M_1}(y)$ is uniformly $\mathbf{0}'$-computable.
- *Inductive step ($j-1 \to j$):* Given uniformly $\mathbf{0}^{(j-1)}$-computable approximations $\hat{q}_{M_{j-1}}(y, t)$ within $2^{-t}$, the halting probability of $M_j(x)$ on output $b \in \{0,1\}$ is
  $$p_b^{M_j}(x) = \sum_{\pi \text{ halts with } b} 2^{-c(\pi)} \prod_{m=1}^{r(\pi)} q_{M_{j-1}}(y_m)^{b_m}(1 - q_{M_{j-1}}(y_m))^{1 - b_m}.$$
  Taking truncated sums over paths $\pi$ of length $\le u$ with edge weights $\max(0, \hat{q}_{M_{j-1}}(y_m, u + r(\pi) + c(\pi) + 2) - 2^{-(u + r(\pi) + c(\pi) + 2)})$ and cumulative running maxima produces a uniformly $\mathbf{0}^{(j-1)}$-computable non-decreasing rational sequence $\tilde{p}_{b,s}^{M_j}(x) \uparrow p_b^{M_j}(x)$. Hence $p_b^{M_j}(x)$ is uniformly $\mathbf{0}^{(j-1)}$-left-c.e., so $q_{M_j}(x)$ is uniformly $\mathbf{0}^{(j)}$-computable.
- *Final comparison ($j=k$):* Since $p_1^{M_k}(x) \ne p_0^{M_k}(x)$ under `(C0)`, $\mathbf{0}^{(k)}$ approximates both $\mathbf{0}^{(k-1)}$-left-c.e. reals to tolerance $2^{-t}$ until $|\tilde{p}_{1,t} - \tilde{p}_{0,t}| > 2^{1-t}$, deciding $x \in L$ in $\Delta_{k+1}^0$. *(Sketch; semantics unverified.)*

---

## 3. Theorem 2 (SKETCHED) — Section 4 `(H_\rho, C_\eta)` Halting-Slack Side-Channel Override

In the deterministic oracle model (§6), single-level `(H_{\rho_j}, C_{\eta_j})` restricts $L_{M_j}$ to $\mathrm{tt}_{n(\rho_j,\eta_j)}(\mathsf{HALT})$ (`Theorem 4.7`), reducing $n=0$ to computable languages. For **sampled** oracles, this bound collapses whenever $\rho_j < 1$:

**Theorem 2 (SKETCHED — Side-Channel Amplification Collapse).**
*(a) Upper Bound:* For any depth-$k$ stack $(M_k, \dots, M_1)$ in which $M_1, \dots, M_{k-1}$ satisfy `(H0)` and $M_k$ satisfies `(H_{\rho_k}, C_{\eta_k})`, the decided language belongs to $\mathrm{tt}_{n(\rho_k, \eta_k)}^{\mathbf{0}^{(k-1)}}(\mathbf{0}^{(k)})$ (at most $n(\rho_k, \eta_k)$ $\mathbf{0}^{(k-1)}$-computable mind changes, equivalently $\mathbf{0}^{(k-1)}$-truth-table queries to $\mathbf{0}^{(k)}$). Under `(H0, C_{\eta_k})`, it belongs to $\mathrm{tt}^{\mathbf{0}^{(k-1)}}(\mathbf{0}^{(k)})$.

*(b) Lower Bound & `n=0` Override:* Fix any prescribed rational floors $\rho_j \in (0, 1)$ and confidence margins $\eta_j \in (0, 1/2)$ for $j = 1, \dots, k-1$ (**even when $n(\rho_j, \eta_j) = 0$ at every inner level!**). Let $\epsilon_j = \min(1 - \rho_j, \frac{1}{2} - \eta_j) > 0$. Then:
1. At level $j=1$, the machine $M_1(y)$ outputting `1` immediately with probability $1 - \epsilon_1$ and running $y$ (`0` on halt) with probability $\epsilon_1$ satisfies $P_{\mathrm{halt}}^{M_1}(y) \ge 1 - \epsilon_1 \ge \rho_1$ and $q_{M_1}(y) \ge 1 - \epsilon_1 \ge \frac{1}{2} + \eta_1$ (deciding only $\Sigma^*$), yet separates $\mathsf{HALT}$ via $q_{M_1}(y) = 1$ ($y \notin \mathsf{HALT}$) versus $q_{M_1}(y) = 1 - \epsilon_1$ ($y \in \mathsf{HALT}$).
2. Inductively at each level $j < k$, testing $\mathbf{0}^{(j)}$-completeness ($\forall n,\, \varphi_e^{(j-1)}(n)\downarrow$ up to majority/threshold blocks $T_n = n + C_j$) encodes $\mathbf{0}^{(j)}$ into a uniform constant gap $\Delta_j > 0$ in $q_{M_j}(e)$ while maintaining `(H_{\rho_j}, C_{\eta_j})`.
3. Consequently, an outer machine $M_k$ with `(H_{\rho_k}, C_{\eta_k})` satisfying strict slack $\rho_k \left(\frac{1/2 + \eta_k}{1/2 - \eta_k}\right)^{n(\rho_k, \eta_k)} < 1$ decides **all of $\mathrm{tt}_{n(\rho_k, \eta_k)}^{\mathbf{0}^{(k-1)}}(\mathbf{0}^{(k)})$**. Whether an outer machine with `(H0, C_{\eta_k})` realizes all of $\mathrm{tt}^{\mathbf{0}^{(k-1)}}(\mathbf{0}^{(k)})$ is open (an absolute perturbation estimate leaves that reverse inclusion unresolved).

*(c) Almost-Sure Halting Dichotomy (`(H1)`):* If an inner machine $N$ satisfies `(H1)` ($P_{\mathrm{halt}}^N(y) = 1$ everywhere), Proposition 4.3 renders $q_N(y) = p_1^N(y)$ uniformly computable; all $\mathsf{HALT}$ side-channels vanish and `(M, N)` collapses to the depth-1 class of $M$.

*(d) Pure Binary-Channel Restriction:* If $N$ is restricted to emit no side-channel beyond $L_N \in \mathrm{tt}_{n(\rho_N, \eta_N)}(\mathsf{HALT})$ (`q_N(y) = \tfrac12 \pm \eta_N`), majority voting with $T_r = O(r / \eta_N^2)$ gives `M` deterministic $L_N$-access up to tunable error $\delta$, deciding $\mathrm{tt}_{n_M}^{L_N}(\mathsf{HALT}^{L_N})$ under strict slack $\rho_M R_M^{n_M} < 1$. *(Sketch; semantics unverified.)*

---

## 4. Theorem 3 (SKETCHED) — Exact Finite-Support Cancellation & Strict-Majority Bounds

Under unrestricted strict majority `(H0, C0)` at both levels ($k=2$):
- By Theorem 1, `Class_2(H0, C0) \subseteq \Delta_3^0`.
- By Theorem 2(b), `Class_2(H0, C0) \supseteq \bigcup_{n} \mathrm{tt}_n^{\mathbf{0}'}(\mathbf{0}'')` (choosing $\eta_2 = 1/4$ and varying $\rho_2 > 0$ with strict slack); whether all of $\mathrm{tt}^{\mathbf{0}'}(\mathbf{0}'')$ is realized is open.

Moreover, for unbounded adaptive mind changes on one-sided sampled oracles ($q_r \in \{0, a\}$, $a \in (1/2, 1)$), a single outer strict-majority machine overcomes arbitrary unknown gap spacing via **zero-bias parity-sign cancellation**:

**Theorem 3 (SKETCHED — Zero-Error Finite-Support Sign Cancellation).** *Let $\mathcal{O}_z$ be a sampled oracle with $q_r = a \in (1/2, 1)$ if $z_r = 1$ and $q_r = 0$ if $z_r = 0$ for finite-support $z \in \{0,1\}^{\mathbb{N}}$. On branch $k \ge 1$, while searching for the $i$-th `1` ($1 \le i \le k$), draw $T_i = i + 10$ samples from $\mathcal{O}_z(r)$:*
- *On `0^{T_i}`: keep sign $S \in \{+1, -1\}$ and advance to $r+1$ (`continue`).*
- *On non-`0^{T_i}`: with probability $\lambda_i = \frac{(1-a)^{T_i}}{1 - (1-a)^{T_i}}$ flip $S \leftarrow -S$ and advance to $r+1$ (`continue`); with probability $1 - \lambda_i$ record the $i$-th hit (`hit` -> halt at $i=k$, or $i \leftarrow i+1$).*

*Because future steps are oblivious to $S$, every false continuation on $z_r = 1$ cancels term-by-term identically: net `continue` flow is `1` when $z_r = 0$ and `0` when $z_r = 1$, while net `hit` flow is `1 - 2(1-a)^{T_i}` independent of $r = m_i$. Setting $w_0 = \frac{1}{8}$ and $w_k = \frac{3}{2^{k+3} W_k}$ ($W_k = \prod_{i=1}^k (1 - 2(1-a)^{T_i})$) keeps $\sum_{k=0}^\infty w_k < \frac{5}{8} < 1$ and yields the exact signed difference*
$$p_1^M(z) - p_0^M(z) = (-1)^{c+1} 2^{-(c+3)}, \qquad c = \#\{r : z_r = 1\},$$
*deciding finite-support `PARITY(z)` cleanly in `Class(H0, C0)`.*

**Open Boundary Isolation:** Closing the remaining gap between $\bigcup_{n} \mathrm{tt}_n^{\mathbf{0}'}(\mathbf{0}'')$ and full $\Delta_3^0$ under `(H0, C0)` reduces strictly to whether non-c.e. $\Delta_2^0$ no-change transitions (`0 < q_- < q_+ < 1`) can equalize branch weights $W_k$ across non-computably spaced change horizons $t_k$ without incurring a drop $W_{k-1} - W_k > 2^{-(c+2)}$.

---

## 5. Verification Summary

- **Lean 4.35.0 (`PostselectionNesting.lean`):** Pure `Init`, `0 sorryAx`, verifies: `exact_cancellation_cleared`, `exact_hit_numerator`, `two_mul_pow_lt`, `exact_parity_alternating_sum`, `budget_strictly_lt_one`, `n0_side_channel_threshold`, `side_channel_confidence_margin`, `strict_slack_positive_gap`, `strict_slack_halved_gap`.
- **Exact-Rational Verifier (`verify_postselection_v1.py`):** Uses `fractions.Fraction` over all finite-horizon Markov/Bernoulli propagations (`c = 0..8`, sparse gaps, $m \in \{5, 8, 10\}$ Theorem 4.7 $n=0$ side-channel gaps, and strict-slack margins).
