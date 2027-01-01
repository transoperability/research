## 1.0.3 (January 1, 2027)

Changes relative to candidate 1.0.3 (following post-release review):

- **Section 2.2 (`GCOPY_G` paragraph, last sentence).** Replaced the unproved statement that copying fidelity degrades by Schur's orthogonality factor with the exact proved statement (for a real orthogonal irreducible representation of dimension $d_\rho > 1$, the normalized triple-sum ratio of Theorem 2(2) equals $1/d_\rho$ by Schur orthogonality) and stated explicitly that identifying it with the squared copying fidelity is conjectured, not proved.

# Changelog

## 1.0.3 — January 1, 2027
- **Post-release review repairs above public `1.0.2` (`10.5281/zenodo.25849925`):**
  - **Title:** Narrowed the title across `paper.tex`, PDF metadata, `README.md`, and `CITATION.cff` to *"Bias shifts, an orthogonal witness and gauge chord identities motivated by exact quantum transducers"* to match the algebraic results proved in the paper.
  - **Theorem 1(2) ($p_1 \to 0^+$ limit):** Corrected the limit of $\tilde{U}(a,b)$ as $b/a \to \pm\infty$ ($a > 0$) to the block anti-diagonal orthogonal matrix $\pm\begin{pmatrix}0&H\\I_2&0\end{pmatrix}$ with $H = \tfrac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ (replacing the false $\pm 1$ block-diagonal statement).
  - **Fidelity / promise scoping:** Scoped Theorem 1(1) to an affine bias-shift map on acceptance probabilities (no explicit one-qubit circuit claimed), Theorem 1(2) to equality of squared matrix entries $\tilde{U}(a,b)_{00}^2 = \tilde{U}(a,b)_{01}^2 = p_1 \le 1/2$ (distinguishing-promise link marked conjectural), and Block 4 to triple-sum ratio $1/2$ (copying-fidelity link marked conjectural).
  - **Block 3 gauge midpoint chord:** Replaced the false $d=1$ distinguishability claim with the exact midpoint-chord lower bound $\max(\|W-I\|,\|W-\omega I\|) \ge \eta^*(d) = |1-e^{i\pi/d}|$ for $d \ge 2$ and $\omega = e^{2\pi i/d}$, and clarified the role of $N$ in $\mu_d^N$.
  - **Theorem 2(3) composition monotonicity:** Changed $c \ge 0$ to $c \ge 1$ (since strict monotonicity in $W_R$ fails at $c=0$: $f(1,1)=f(1,2)=4$), added partial derivatives, and marked $W_U \le 4(W_{AA}+cW_R(1+W_{AA}))$ and $D \ge 16cK+1$ as assumed upper-bound templates rather than consequences of the sequential bound alone.
  - **Open Questions & Schur orthogonality:** Removed the settled $A_4,S_4$ triple-sum question and added the short analytic Schur-orthogonality proof showing the normalized ratio equals $1/d_\rho$ for every finite group $G$ and real orthogonal irrep $\rho$ of dimension $d_\rho$, plus the explicit $S_3$ rotation/reflection matrices for $\rho$.
  - **References & scope matrix:** Added DOI `10.22331/q-2024-08-23-1444` to `[bjy2024]`, added Dubus and Roland (`arXiv:2610.02133`) as `[dr2026]`, removed `"out of 6 elements"` in Block 4, and updated Table 1 for Blocks 2 and 3 (including the 50 phase-blind points $z_k$).
  - **Header hygiene & version metadata:** Updated version headers in the companion `.py`, `.c`, and `.lean` files to `1.0.3` (softening overclaiming header comments in `.lean` to match the scope matrix), removed the top-level `doi:` and page-1 own-DOI line for the release candidate, and listed `Prior public versions` in `README.md`.

## 1.0.2 — January 1, 2027
- Relative to public `1.0.1` (`10.5281/zenodo.25832334`), this version added the definitions of $p_0,p_1,\Phi_{p_0,p_1},M(a,b),\mu_d,s=2\rho_{11}$, the verification-scope table, and the corrected bibliography below. (The previous `1.0.1` note described the reviewed candidate `1.0.1-rc1`, whose content differed from public `1.0.1`.)

## 1.0.1 — December 31, 2026
- Candidate-stage additions incorporated into public `1.0.2`: closed-form $\Phi_{p_0,p_1}$ and $\delta_{\mathrm{eff}}$, explicit $M(a,b)$, gauge class $\mu_d^N$, matrix coefficient $s=2\rho_{11}$, scope table, bibliography corrections, topic-before-house keyword ordering, and fail-closed `--negative` parsing.

## 1.0.0 — December 31, 2026
- Initial manuscript certifying six algebraic blocks and bundling Python 3, ISO C99, and Lean 4 companion files.
