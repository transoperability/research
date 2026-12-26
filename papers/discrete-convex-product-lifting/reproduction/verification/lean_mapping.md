# Lean verification of direct-product lifting
STATUS: COMPLETE

| Claim / Theorem | Lean File (`raw/G15DiscreteConvexLifting.lean`) | Exact Theorems | Axioms |
|---|---|---|---|
| Extension preservation under tensor sum | `G15DiscreteConvexLifting.lean` | `G15DiscreteConvexLifting.separable_uj_preserved` | `[propext, Quot.sound]` |
| Global D-convexity face projection | `G15DiscreteConvexLifting.lean` | `G15DiscreteConvexLifting.global_dconvex_projects_to_factor` | `[propext, Quot.sound]` |
| Zero-padding separation preservation | `G15DiscreteConvexLifting.lean` | `G15DiscreteConvexLifting.zero_padding_preserves_separation` | none |

Compiled with `-DwarningAsError=true`, `Init`-only (zero Mathlib, zero `sorryAx`, zero `native_decide`) on Lean 4.35.0 by (`2026-12-05 01:50 KST`).
