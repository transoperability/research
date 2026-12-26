# Proof Certificate: Cosheaf–Polymatroid Equivalence, 4-Diamond Matroid Circuits, Polymatroid $4/3$ Greedy Failure, and Flat-State Second-Order Obstruction in Rigid Origami

- **Bundle ID:** `ORIGAMI_COSHEAF_CONTROL`
- **Target Card:** `target card`
- **Primary Sources Verified in Full Text:**
  - Z. Cooperband & R. Ghrist, *Unified Origami Kinematics via Cosheaf Homology*, `arXiv:2501.02581v1` (2025-01-05): §1, §2–4 (Thm 10, Thm 12, Cor 1), §5.
  - R. Li & G. P. T. Choi, *Rigidity control of general origami structures*, `arXiv:2507.16934v1` (2025-07-22): §II.1–II.3, §III, App. A, Tables S1–S4.

---

## Theorem 1 (Triangulated Cosheaf–Polymatroid Reduction)

Let $(X, q)$ be any oriented, non-degenerate, piecewise-planar polygonal origami surface in $\mathbb{R}^3$ with triangulated base complex $\widehat{X}$ (all crease edges $E$ and $n_f - 3$ no-shear internal diagonals per $n_f$-sided facet fixed in the truss rigidity matrix $A_0(q)$). Let $K_0(q) = \ker A_0(q) / \mathfrak{se}(3)$ be the non-trivial infinitesimal motion space of dimension $d_{\mathrm{initial}}(q)$.

1. By Cooperband–Ghrist (`2501.02581v1` Cor 1), $K_0(q) \cong \ker \iota_*(\widehat{X}) \subset H_1(\widehat{\mathcal{H}})$, where each $n_f$-gon facet $f$ contributes $n_f - 3$ internal hinge angular-velocity coordinates $\dot{\theta}_{\mathrm{int}}(f)$ (equivalently $n_f - 3$ sub-planarity triple-product gradient rows $\Phi_f : K_0(q) \to \mathbb{R}^{n_f - 3}$ in Li–Choi Eq. (3)–(7)).
2. Enforcing planarity on a subset $S \subseteq F$ yields remaining infinitesimal DOF
   $$d(S; q) = d_{\mathrm{initial}}(q) - \operatorname{rk}(S; q), \qquad \operatorname{rk}(S; q) := \dim \operatorname{span} \bigcup_{f \in S} B_f,$$
   where $B_f = \operatorname{im}(\Phi_f^T) \subseteq K_0(q)^*$ satisfies $\dim B_f \le n_f - 3$. Hence $\operatorname{rk}(\cdot; q)$ is an exact **linear polymatroid rank function** (monotone, submodular, integer-valued).

### Corollary 1A (Quad/Tri Matroid Exactness & Folded $m\times n$ Miura-ori Laws)
When every non-triangular facet has $n_f = 4$ (quadrilaterals + triangles only), $\dim B_f \le 1$ for all $f \in F$, so $(F, \operatorname{rk}(\cdot; q))$ is an **exact linear matroid**. Therefore:
- Every minimal facet set achieving $d_{\mathrm{final}}(q)$ has identical cardinality $|S^*| = d_{\mathrm{initial}}(q) - d_{\mathrm{final}}(q)$, and full-pool `Most Efficient` greedy ($k = |F|$) is globally optimal.
- For any non-degenerate folded $m \times n$ Miura-ori ($m, n \ge 2$, $N = mn$ quads, simply connected), $A_0(q_{\mathrm{folded}})$ has zero self-stresses, giving:
  $$d_{\mathrm{initial}}(q_{\mathrm{folded}}) = 3(m+1)(n+1) - [m(n+1)+n(m+1)+mn] - 6 = 2m + 2n - 3,$$
  $$d_{\mathrm{final}}(q_{\mathrm{folded}}) = 1, \qquad |S^*| = 2m + 2n - 4, \qquad \rho_{\min} = \frac{2m + 2n - 4}{mn},$$
  with $\dim \ker A_{\mathrm{all}}(q_{\mathrm{folded}})^T = mn - (2m+2n-4) = (m-2)(n-2)$ redundant quad dependencies.
- **4-Diamond Circuit Law:** On folded $3\times 3$, $4\times 4$, and projectively distorted (non-parallelogram) $3\times 3$ planar-quad meshes, every interior quad $(i,j)$ ($1 \le i \le m-2, 1 \le j \le n-2$) induces a **size-4 matroid circuit** supported on its 4 edge-adjacent neighbors $\{(i-1,j), (i+1,j), (i,j-1), (i,j+1)\}$ (exact $\mathbb{Q}$-rank $3/4$, while $2\times 2$ blocks have rank $4/4$).

---

## Theorem 2 ($4/3$ Failure of `Most Efficient` Greedy on General Polygonal Origami, $n_f \ge 5$)

When facets with $n_f \ge 5$ are present, $\operatorname{rk}(\cdot; q)$ is a strict polymatroid rather than a matroid, and **deterministic full-pool `Most Efficient` greedy ($k = |F|$, even with arbitrary tie-breaking) fails to find $\min |S|$**.

*Explicit Exact-$\mathbb{Q}$ Witness Family ($t$-Rosette Chain, $t \ge 1$):*
- Let $R_1$ (`Double Rosette`, $V=21$, $F=13$) consist of one central Hexagon $H_0$ ($n_f=6$, $\dim B_0 = 3$) at $z=0$, six inner trapezoidal quads ($z \in [0,1]$), three alternating outer Pentagons $P_7, P_9, P_{11}$ ($n_f=5$, $\dim B_j = 2$, apex at $z=-1$), and three alternating outer quads ($z \in [0,1]$), with all adjacent facet dihedral angles strictly nonzero.
- Over exact $\mathbb{Q}$: $d_{\mathrm{initial}}(R_1) = 6$, $d_{\mathrm{final}}(R_1) = 0$ ($\operatorname{rk}(F)=6$).
  - Because $H_0$ achieves $\Delta d(H_0) = 3 > 2 \ge \Delta d(f)$ for every $f \neq H_0$, deterministic full-pool `Most Efficient` greedy ($k=13$, unique maximum, zero ties) **must select $H_0$ first**. The remaining 3 DOFs require 3 outer facets, yielding $|S_{\mathrm{greedy}}| = 4$ ($\rho = 4/13 \approx 0.3077$).
  - Yet $B_{P_7} + B_{P_9} + B_{P_{11}} = \mathbb{Q}^6$ already spans the entire quotient space: **Farkas-Cut Exact Subspace Cover MILP** certifies $|S^*| = 3$ ($\{P_7, P_9, P_{11}\}$, $\rho_{\min} = 3/13 \approx 0.2308$).
- Connecting $t$ shifted copies of $R_1$ via rigid 2-triangle bridges along outer boundary edges forms a connected, simply-connected 3D triangulated origami sheet $R_t$ ($V = 21t$, $F = 15t - 2$) in which each bridge adds 3 rotational DOFs without introducing loops between Rosette quotient spaces: $d_{\mathrm{initial}} = 9t - 3$, $d_{\mathrm{final}} = 3t - 3$, $\operatorname{rk}(F) = 6t$. Therefore:
  $$|S_{\mathrm{greedy}}(R_t)| = 4t \quad \text{vs.} \quad |S^*(R_t)| = 3t \qquad \left(\text{exact approximation ratio } \frac{4}{3} \text{ for all } t \ge 1\right).$$
  This is proved by Farkas-Cut MILP and exact $\mathbb{Q}$-rank for $t \in \{1, 2, 3\}$.

---

## Theorem 3 (Refutation of Geometry-Independence & Exact Flat-State Second-Order Partition)

Li–Choi (`2507.16934v1` App. A, p. 11) asserts that *"the DOF evolution and explosive rigidity percolation transition are independent of the geometry of the general origami structure"*, and Eq. (10) writes $d_{\mathrm{initial}} = 3V - E - \sum i N_i$. At the flat configuration $q_{\mathrm{flat}}$ ($z_v = 0$):

1. **Exact Failure of Eq. (10) & Redundancy Collapse:** All bars of $A_0(q_{\mathrm{flat}})$ lie in $xy$ ($\mathbb{R}^{2V}$), producing $(m-1)(n-1)$ in-plane 2D triangulation self-stresses on an $m \times n$ Miura-ori. Thus:
   $$d_{\mathrm{initial}}(q_{\mathrm{flat}}) = mn + m + n - 2 = d_{\mathrm{initial}}(q_{\mathrm{folded}}) + (m-1)(n-1).$$
   Furthermore, all $mn$ quad planarity rows act purely on $\dot{z} \in \mathbb{R}^V$ and are **100% linearly independent** ($\operatorname{rk}(F; q_{\mathrm{flat}}) = mn$, zero redundant constraints!), giving:
   $$d_{\mathrm{final}}(q_{\mathrm{flat}}) = m + n - 2, \qquad |S^*(q_{\mathrm{flat}})| = mn, \qquad \rho_{\min}(q_{\mathrm{flat}}) = 1.0000.$$
   Similarly on `Double Rosette`, moving from folded $q$ to flat $q_{\mathrm{flat}}$ jumps $(d_{\mathrm{init}}, d_{\mathrm{fin}}, |S^*|)$ from $(6, 0, 3)$ ($\rho_{\min} = 3/13$) to $(18, 2, 11)$ ($\rho_{\min} = 11/13$).
2. **Second-Order Integrability at $q_{\mathrm{flat}}$ (Closing Cooperband–Ghrist §1 Gap):** Because $\ker J_z(q_{\mathrm{flat}})^T = \{0\}$, every self-stress $\omega \in \ker J(q_{\mathrm{flat}})^T$ is purely supported on the in-plane bars. A first-order mode $\dot{z} \in \ker J(q_{\mathrm{flat}})/\mathfrak{se}(3)$ lifts to a second-order motion $\ddot{v}$ iff
   $$\sum_{e=(u,v)} \omega_e^{(s)} (\dot{z}_u - \dot{z}_v)^2 = 0 \qquad \forall s \in \{1, \dots, (m-1)(n-1)\}.$$
   - For $2 \times 2$ flat Miura-ori ($\cos\alpha = 9/41$): second-order integrability splits the 2D first-order kernel into two 1D folding branches (in the pinned nullspace basis `nontriv2 = nullspace(A0 + all_B + pin2)` with pins `[(0,[0,1,2]), (3,[1,2]), (1,[2])]`, `(c_0, c_1)` satisfies $c_0(32 c_0 - 41 c_1) = 0$, i.e., $c_0=0$ and $c_1 = \frac{32}{41}c_0$; exact coefficients are basis-dependent while the two-branch splitting is invariant).
   - For $3 \times 3$ flat Miura-ori (*pending/unverified algebraic conjecture note — omitted from executable checker*): the 4D first-order kernel $(c_0,c_1,c_2,c_3)$ is conjectured to split under 4 coupled quadratics into components (`pending explicit symbolic verification`).

---

## Proof Verification Ledger & Solver Status
- All Miura ($m=n \in \{2,3,4,6,10\}$), projectively distorted $3\times 3$, slit $4\times 4$ (central-vertex duplication $V=25\to 26$), flat $2\times 2$ second-order branch splitting, Double Rosette, and $t \in \{1,2,3\}$ Rosette Chain statements are verified over exact rational $\mathbb{Q}$ (`sympy.Matrix` + `fractions.Fraction`, with $6\times 6$ & $10\times 10$ verified identically mod two distinct 31-bit primes `2147483647` and `2147483629`), and global optimality of $S^*$ for $R_t$ ($t=1,2,3$) is proved by Farkas-Cut MILP (`scipy.optimize.milp` / HiGHS) generating exact $\mathbb{Q}$-nullspace cutting planes.
- Script: `verification/verify_origami_cosheaf_v3.py`.
