# PRESEAL - MATHEMATICA_CAYLEY_RHO_AB

- Timestamp: 2026-12-02T03:31:00+09:00
- Primary Reference: `arXiv:2611.38617v1` (Fokam Souop & Bitjoka, Nov 2026, *Degree deficiency, rigidity and a spectral obstruction for induced embeddings into abelian Cayley graphs*, Problem 1, Example 4.18, Proposition 4.19, Theorem 4.5, Table 3)
- Target Problem: Determine the exact values of $\rho_{\mathrm{ab}}(B')$ and $\rho_{\mathrm{ab}}(H)$ in $\{6, 7, 8\}$ (Problem 1), and test minimum degree / order bounds for $G_T$ ($T$ tree with $\Delta(T) \le 3$).

## Pre-Registered Falsifiable Predictions

- **P1 (Degree-7 Upper Bounds for $B'$ and $H$):**
  Extract and independently verify explicit induced abelian Cayley embeddings of degree $d = 7$ for $B'$ ($n=13, m=18$) into $\mathrm{Cay}(\mathbb{Z}_2 \times \mathbb{Z}_{16}, S_{B'})$ ($|S_{B'}| = 7$) and for $H$ ($n=16, m=24$) into $\mathrm{Cay}(\mathbb{Z}_{42}, S_H)$ ($|S_H| = 7$), unconditionally establishing $\rho_{\mathrm{ab}}(B') \le 7$ and $\rho_{\mathrm{ab}}(H) \le 7$ (sharpening Table 3's upper bound $8$).
- **P2 (Universal Degree-6 Obstruction vs Existence via HNF Decision Search):**
  - First, verify all four degree-6 signatures $(k, j)$ with $2k + j = 6$ on $J$: splits $(2,2)$, $(1,4)$, $(0,6)$ yield finite universal group orders $|\mathcal{P}| \in \{12, 16, 20, 28\}$ (and exhaustively check all valid $(2,2)$ order-28 embeddings too, independently of $\eta(H)=36$ and $\eta(B')=30$).
  - Second, exhaustively enumerate via Hermite Normal Form (HNF) all induced generator-labelings of $B'$ and $H$ over split $(3, 0)$ (and $(2,2), (1,4), (0,6)$). Either zero valid systems exist in $\mathcal{P}$ (proving universally $\rho_{\mathrm{ab}} \ge 7$, hence **exact $\rho_{\mathrm{ab}} = 7$**), OR any surviving $\mathcal{P}$-system immediately produces an explicit finite quotient host of degree $6$ (**exact $\rho_{\mathrm{ab}} = 6$**).
- **P3 ($G_T$ Host Degree Test for $p \ge 2$):**
  Construct an explicit abelian Cayley embedding (or check degree $7$ vs $8$) for $G_{K_2}$ ($p=2, n=22$ vertices) and general $G_T$ ($p$-vertex tree) to determine whether $\rho_{\mathrm{ab}}(G_T) \le 7$ holds beyond $H = G_{K_1}$.
- **P4 (Formal Lean 4.35.0 `Init` + `-I -B -O` Verification):**
  Formalize exact verification of the witnesses, Erdős–Kelly / degree-6 HNF impossibility certificates, and adversarial negative controls in Lean 4 `Init` (`0 sorryAx`, `[propext, Quot.sound]`) plus standalone Python `-I -B -O` verification (`0 FAIL`).
