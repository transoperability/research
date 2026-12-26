# Verification and replay scope

| Check | Result and scope |
| --- | --- |
| Lean reduction | `Warp.K10.Final` and `Statements.lean` check the reduction using Lean 4.35.0 and Mathlib v4.35.0. The main theorem takes A(9,3) ≤ 40 and the exclusions of the 154 cells as inputs. The axioms are `propext`, `Classical.choice` and `Quot.sound`. |
| Direct certificates | Separate integer checks agree on all 231 numerators. The first numerator is 113,627, and the minimum margin is 2.274 words. Lean proves soundness of the inequality and checks the bounds with `native_decide`. Increasing one stored numerator by 1 makes the Lean check false. Catalogue binding is checked outside Lean. |
| 50/57 parity reduction | The replay reconstructs four OPB inputs with 7,448 rows each and checks all 37 integer contradiction leaves. Missing-leaf and duplicate-leaf controls are rejected. |
| Cell and shard indexes | The light checker verifies the 154-cell index, the detached evidence references and the 231 embedded bounds. |
| Quotient classes | Burnside counting gives 213 kernel classes and 80 core classes. The archive links 79 classes to 43,825 saved job records. Full replay requires the detached DRAT files. |
| Overlap bound | The LP checks use μ₉(21) = 2. The [scope record](evidence/overlap-audit.md) describes the interval and profile coverage of the comparison. |

See [Reproduce](REPRODUCE.md) for commands and [the companion inventory](evidence/COMPANION.md) for the full inputs.
