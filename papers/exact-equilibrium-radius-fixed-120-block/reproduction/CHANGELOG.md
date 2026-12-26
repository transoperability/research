# Changelog

## 1.0.2 (2026-12-22)

Applied corrections following post-release review:

- **Section 2, first paragraph:** Corrected the layer count from $17$ horizontal layers to $61$ horizontal layers (layer $1$ resting on the table), specifying the tower tops reaching layers $17$, $49$, and $61$.
- **Section 2, equilibrium definition & clearance cap:** Clarified $M_e \in \mathbb{R}$ (with rational nominal values) and noted that $R_{\mathrm{cap}}$ is attained by $31$ non-contacting pairs, among them $(B_0, C_{1,1})$ and $(C_{4,1}, C_{7,5})$.
- **Section 3, Proposition 3 & Proof of Theorem 1:** Updated $\lambda \in [0,1)$ to include $\delta = 0$, and explicitly justified non-emptiness of the table contact interval using $x_{B_{16}} = -9153392807/25000000000$.
- **Section 5 (Open Questions) & Metadata:** Restructured Open Questions into the four labeled parts (*Settled.*, *Open.*, *Decisive step.*, *Start here.*), added both official organization URLs on page 1, and explicitly labeled the concept DOI and previous version DOI. All theorems, proofs, Table 1, and `verify_overhang120.py` are unchanged.

## 1.0.1 (2026-12-22)

Applied targeted corrections following post-release review:

- **Lemma 2 (Section 3):** Narrowed the universal statement over all displacements of norm $\rho \in (R^*, R_{\mathrm{cap}})$ to the existential statement proved by the explicit bad displacement ($\delta_v = +\rho$ on the 22-block sub-tower $A$, $\delta_{C_{7,29}} = -\rho$, $\delta_v = 0$ otherwise), updated the closing proof sentence accordingly, and added a remark noting that a uniform shift $\delta \equiv \rho$ with $M'_e = M_e + \rho f_e$ stays strictly feasible for $\rho < |p_{\mathrm{table}}|$. Theorem 1, $R^*$, $\Delta(\rho)$, Table 1, and the verification script are unchanged.
- **Proof of Theorem 1 (Section 3):** Distinguished the minimum interval half-width $(1-|x_u-x_v|)/2 = 1096608637/500000000000 \approx 0.0021932$ (at $S_{14}\to B_{15}$) from the minimum footprint margin $3167004901941/2545720000000000 \approx 0.00124405$ (at $S_3\to S_4$ at $S_3$).
- **Abstract, Section 3, and Section 4:** Clarified that each variable elimination produces a factor on at most 2 remaining variables (forming local tables of at most 3 variables).

## 1.0.0 (2026-12-20)

- Initial release.
