# Proof & Algebraic-Geometric Certificate: Polarised Closure Invariant Dimension Collapse, Forward-Model Blindness, and Cycle-Frame Conditioning on Incomplete Graphs

- **Bundle ID:** `ASTRA_POLARISED_CLOSURE_INCOMPLETE`
- **Target Card:** `target card`
- **Primary Source Verified in Full Text:** V. Kumar, R. Nityananda, & J. Samuel, *Closure Invariants for Polarised Radio Interferometric Observations: a graph theoretical approach*, `arXiv:2407.00583v1` (2024-06-30), §1–§5.

---

## Theorem 1 (Gauge-Orbit Quotient Formula & Bipartite Stabilizer Hierarchy)

Let $G = (V, E)$ be a connected interferometric baseline graph on $N = |V|$ stations and $M = |E|$ baselines with first Betti number $\beta_1(G) = M - N + 1$. Each edge $(a, b) \in E$ carries $2 \times 2$ complex visibility $\mathbf{M}_{ab} = \mathbf{G}_a \mathbf{S}_{ab} \mathbf{G}_b^\dagger$ under local antenna gain group $\mathcal{G} = \mathrm{GL}(2,\mathbb{C})^N$ ($\dim_{\mathbb{R}} \mathcal{G} = 8N$). The infinitesimal gain-action map $\mathcal{D}_S : \mathbb{R}^{8N} \to \mathbb{R}^{8M}$, $(\delta \mathbf{G}_a) \mapsto (\delta \mathbf{G}_a \mathbf{S}_{ab} + \mathbf{S}_{ab} \delta \mathbf{G}_b^\dagger)$, satisfies:
$$N_{\mathrm{inv}}(G) = 8M - \operatorname{rank}_{\mathbb{R}}(\mathcal{D}_S) = 8\beta_1(G) - 8 + \dim_{\mathbb{R}} \mathrm{Stab}_{\mathcal{G}}(S).$$
1. **Non-bipartite with $\beta_1 \ge 2$ ($G$ contains an odd cycle):** Generic $\mathbf{S}$ is stabilized only by global phase $e^{i\phi}\mathbf{I}_2 \in U(1)$ ($\dim_{\mathbb{R}}=1$), giving $8\beta_1(G) - 7$ real invariants (`49` at $N=6, |E|=12, \beta_1=7$; exact $\mathbb{Q}[i]$ `DomainMatrix` rank `47/48`). For odd unicyclic graphs ($\beta_1 = 1$, e.g., $C_3$), the generic stabilizer has $\dim_{\mathbb{R}} = 2$ (compact $U(1)\times U(1)$ when eigenvalues of $H_-H_+^{-1}$ are real, non-compact $\mathbb{C}^\times$ when non-real conjugate), giving $8M - r_S = 2$.
2. **Bipartite with $\beta_1 \ge 2$ ($V = A \sqcup B$):** Scaling $\mathbf{G}_a = r e^{i\phi} \mathbf{I}_2$ ($a\in A$) and $\mathbf{G}_b = r^{-1} e^{i\phi} \mathbf{I}_2$ ($b\in B$) leaves every $\mathbf{S}_{ab}$ fixed, elevating $\mathrm{Stab} = \mathbb{C}^*$ ($\dim_{\mathbb{R}}=2$) and yielding $8\beta_1(G) - 6$ (`26` on $K_{3,3}$; `18` on $K_{3,3}-e$; exact $\mathbb{Q}[i]$ rank `46/48`).
3. **Single even cycle ($\beta_1 = 1$, e.g., $C_4$):** Stabilizer equals the $\mathbb{C}^* \times \mathbb{C}^*$ centralizer of a single $2\times 2$ covariant matrix ($\dim_{\mathbb{R}} = 4$, exact $\mathbb{Q}[i]$ rank `28/32`), leaving `4` invariants rather than $8(1)-6=2$.

### Corollary 1A (Unpolarised & Co-Polarised Rank Collapse of the KNS Frame)
In Kumar–Nityananda–Samuel (`2407.00583v1` §3), covariant/advariant construction assumes non-degenerate frame vectors ($\mathbf{v}_1 \times \mathbf{v}_2 \neq \mathbf{0}$).
- When the source is **unpolarised** ($\mathbf{S}_{ab} = s_{ab} \mathbf{I}_2$), the orbit slice quotient drops from $8\beta_1 - 7$ to $2\beta_1 - 1$ (`49 -> 13` on $N=6, |E|=12$).
- When all baselines lie in a **single commuting polarisation axis** ($\mathbf{S}_{ab} = \mathrm{diag}(u_{ab}, v_{ab})$), the cross-product frame vanishes ($\mathbf{v}_1 \times \mathbf{v}_2 = 0$) and the Jacobian rank of the 49 invariants drops from `49` to `2(2\beta_1 - 1) = 26`.

---

## Theorem 2 (Forward-Model Ring Identifiability & EVPA-Twist Activation)

On the quasi-EHT polarised Gaussian ring family (`2407.00583v1` §5) parametrized by $\theta = (F_0, R, \sigma, A_1, \phi_1, x_0, y_0, m_0, \chi_0, k_\chi)$:
1. Global uniform sky transformations $\mathbf{B}(\mathbf{x}) \mapsto \mathbf{A} \mathbf{B}(\mathbf{x}) \mathbf{A}^\dagger$ ($\mathbf{A} \in \mathrm{GL}(2,\mathbb{C})$) and phase shifts $e^{-i \mathbf{b}\cdot \mathbf{x}_0}\mathbf{I}_2$ are absorbed identically into $(\mathbf{G}_a)_{a\in V}$, placing total flux $F_0$, centroid $(x_0, y_0)$, and global EVPA offset $\chi_0$ strictly in the closure Jacobian kernel.
2. When EVPA is spatially uniform ($k_\chi = 0$), $\mathbf{B}(\mathbf{x}) = I(\mathbf{x}) R(\chi_0)\mathrm{diag}(1+m_0, 1-m_0)R(\chi_0)^T$ has constant coherency direction across the entire sky, so **linear polarisation fraction $m_0$ is identically absorbed into uniform $\mathbf{A} \in \mathrm{GL}(2,\mathbb{C})$** (rank `4/6` on structural subset $[R, \sigma, A_1, \phi_1, m_0, k_\chi]$). Introducing azimuthal EVPA twist ($k_\chi \neq 0$) breaks global $\mathrm{GL}(2,\mathbb{C})$ symmetry and restores full structural rank `6/6` ($\sigma_{\min} = 0.5235$).

---

## Theorem 3 (Minkowski 4-Frame Conditioning, Exact Fisher Invariance, & Non-Additivity of Tree Conditioning)

Across all $384$ spanning trees $T$ of the $N=6, |E|=12$ incomplete graph $G$:
1. Using a fixed naive Minkowski frame `(0,1,2,3)` yields first-order covariance condition numbers $\kappa(\Sigma_I(T))$ spanning $4.24 \times 10^5$ to $3.91 \times 10^{18}$ ($9.21 \times 10^{12}\times$ spread; `MaxSNR` tree hits $1.08 \times 10^{13}$), corrupting even full-covariance Fisher matrix $F_{\mathrm{full}}$ by $2.98\%$.
2. Applying **optimal Minkowski 4-vector Gram frame selection** reduces `Best` conditioning $56\times$ to $7.57 \times 10^3$, `MaxSNR` by $2.5 \times 10^8\times$ to $4.34 \times 10^4$, and `Worst` by $4.16 \times 10^{10}\times$ to $9.40 \times 10^7$, **restoring exact full-covariance Fisher invariance** across the three selected trees ($\max \|\Delta F_{\mathrm{full}}\|/\|F_{\mathrm{full}}\| = 2.77 \times 10^{-9}$, $\log\det F_{\mathrm{full}} = 59.705449$).
3. Even after optimal frame selection, $\kappa(\Sigma_I(T))$ still spans $12{,}415\times$ across tree topologies (`Worst/Best`), diagonal-likelihood $\lambda_{\min}(F_{\mathrm{diag}})$ drops $12.05\times$, and Monte Carlo excess kurtosis rises from `0.42` (`Best`) to `1.90` (`Worst`). Crucially, edge-additive `MaxSNR` graphic-matroid greedy (`sum(1/|S|)=3.26`) gets `4.34e4` vs `Best` `7.57e3` (`sum(1/|S|)=3.72`), proving cycle-walk conditioning is non-additive in edge weights.
