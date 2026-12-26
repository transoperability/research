# Lean verification of the non-adaptive future-goal observation gap
STATUS: COMPLETE

| Claim / Theorem | Lean File (`raw/G30NonAdaptiveGap.lean`) | Exact Theorems | Axioms |
|---|---|---|---|
| Pair-cover lower bound ($\|Q\| \ge n-1$ for $\varepsilon \le 1$) | `G30NonAdaptiveGap.lean` | `G30NonAdaptiveGap.pair_cover_at_most_one_omitted` | none |
| `OneHotClass n` has $\mathrm{TD}_{\max} = 1$ | `G30NonAdaptiveGap.lean` | `G30NonAdaptiveGap.onehot_td_eq_one` | `[propext]` |
| `OneHotClass n` forces $\|Q\| \ge n - 1$ for $\varepsilon \le 1$ | `G30NonAdaptiveGap.lean` | `G30NonAdaptiveGap.onehot_nonadaptive_blowup` | `[propext]` |

Compiled with `-DwarningAsError=true`, `Init`-only (zero Mathlib, zero `sorryAx`) on by (`2026-12-04 20:02 KST`).
