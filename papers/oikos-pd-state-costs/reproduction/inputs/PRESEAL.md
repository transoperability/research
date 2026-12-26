# PRESEAL — `OIKOS_PD_STATE_COSTS_20261202` (`arXiv:2611.36033v1`)

- **Target:** Omar Muhammad & Amrit Mahendra Joseph (IISc), *Equilibrium Thresholds in the Repeated Prisoner's Dilemma with State Costs*, `arXiv:2611.36033v1 [cs.GT]` (26 Nov 2026), §4.5 & §5 Conjectures:
  - Conjecture 1: $\lambda_3 = \lambda_{\mathrm{alt}} := \min\bigl\{\frac{T-R}{2}, \frac{T+S}{2}-P\bigr\}$ (`0` if $T+S \le 2P$).
  - Conjecture 2: $\lambda_4 = \max\{\lambda_2, \lambda_{\mathrm{alt}}\}$.
- **Claims Sealed Before Exhaustive Run:**
  - `C1` (`general`): Full unconditional proof of $\lambda_3 = \max\{0, \lambda_{\mathrm{alt}}\}$ for ALL Prisoner's Dilemma games ($T > R > P > S$, $2R > T + S$) and arbitrary finite Moore machine size $m \ge 2$, via Simple-Cycle Hamiltonian Reduction (`L = m`), Raney Cyclic Suffix Density Lemma (`c*` maximizing cyclic prefix score), and 3-case deviation bound (`(m-1)`-state merge $\le (T-R)/m$, pure-$D$ shortcut $< (T-R)/(s'(m-s'))$, mixed Raney shortcut $\le (T-R)/(L_s(m-L_s)) \le (T-R)/4$).
  - `C2` (`general`): Unconditional proof that when $\lambda_2 < \lambda_{\mathrm{alt}}$ ($2P \le R + S$), NO non-defection NE with $v_1 + v_2 \le T + S$ exists for $m \ge 4$, and NO mixed-cycle NE exists for $m \ge 5$, above $\lambda_{\mathrm{alt}}$.
  - `C3` (`exact`): Pure-stdlib exact `Fraction` finite exhaustive certificates (`m=3..10` Raney suffix density `0` exceptions; `1,728` canonical `3`-state Moore machines across `(5,4,1,0)`, `(10,6,2,0)`, `(11,8,2,0)`, `(590,390,0,-1)`; `L=4` `256` & `L=6` `46,656` SPE blocker certificates; `m=4` non-`(C,C)` grim-reset NE census) + `POSCTRL` + `3 NEGCTRL` falsification checks.
  - `C4` (`general`, `OPEN`): Remaining arbitrary-$m$ closure of Conjecture 2 ($\lambda_4 = \max\{\lambda_2, \lambda_{\mathrm{alt}}\}$) when $\lambda_2 \ge \lambda_{\mathrm{alt}}$ or `m=3` general / `m=4` mixed cycles.
