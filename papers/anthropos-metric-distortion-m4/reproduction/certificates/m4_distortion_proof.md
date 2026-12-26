# Proof Certificate — Unconditional `< 3` Uniform-2 Metric Distortion at $m = 4$

## 1. Theorem
Every $4$-candidate election over arbitrary voter weight distributions $w \in \Delta_{23}$ admits a polynomial-time lottery over at most $2$ candidates with uniform weights ($p = 1/2$, including deterministic singletons as $(c, c)$) guaranteeing metric distortion strictly less than $3$:
- **Case $\max_c r_c > 1/3$:** Weighted Veto (`METRIC_DISTORTION_UNIFORM2 C1`) achieves distortion $\le \rho_{\mathrm{unif2}}(r) < 3$.
- **Case $\max_c r_c \le 1/3$:** The deterministic `proj3_best` selector achieves distortion $\le \frac{29}{10} = 2.90 < 3$ across all $4$-candidate metric spaces $\mathcal{M}_4$.

## 2. Proof Architecture
1. **Metric Restriction (`M4Distortion.metric_restrict_3_sound`):** Any $4$-candidate metric $(d, x)$ restricts without loss of constraints to any $3$-candidate subset $T \supseteq S \cup \{c^*\}$, yielding a valid $3$-candidate metric for the marginal distribution $w|_T$.
2. **Exact $\mathcal{M}_3 \to \mathrm{RAYS}_7$ Reduction (`M4Distortion.m3_star_param`, `m3_ray7_bound_tabA/B/C`):** Every $3$-point metric $(d_{01}, d_{02}, d_{12})$ parameterizes via non-negative star parameters $u_0, u_1, u_2 \ge 0$ (`2 d_{ij} = u_i + u_j`). Across all $6$ voter permutations and all $6$ star orderings, `omega` certifies in `Init`-only Lean 4 (`0 sorryAx`) that each of the three $3$-candidate objectives—`tabA` (singleton vs rival), `tabB` (pair vs member), and `tabC` (pair vs third candidate)—is bounded by a conic combination of the $7$ extreme rays $\mathrm{RAYS}_7 = \{0,1\}^3 \setminus \{0\}$.
3. **4,779 Exact Integer Farkas Cores + LRAT Refutation (`raw/m4_gamma29_all4_*`):** After $S_4$ relabeling (`r_0 >= r_1 >= r_2 >= r_3`), the conjunction that all $10$ candidate rules ($4$ singletons, $6$ pairs) fail $\le 29/10$ on some $c^* \in \{0..3\}$ and $u \in \mathrm{RAYS}_7$ yields $10$ disjunction clauses over $252$ Boolean variables, refuted by `4,779` verified integer Farkas dual certificates (`SCALE = 60`) and a pure-Python-replayed LRAT proof.
