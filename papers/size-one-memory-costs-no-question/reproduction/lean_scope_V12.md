# Lean scope — PeczarskiV12AB2cTheorem.lean (claim C4)

File: `verification/crosscheck/PeczarskiV12AB2cTheorem.lean`.
Compiled by the registrar on , 2026-12-09: Lean 4.35.0, `-DwarningAsError=true`, exit 0, no `sorry`.
`#print axioms`: `two_distinct_pairs_exist` uses `propext`, `Quot.sound`; `ab_bp_2c_stateless_wins_in_c` uses `propext`, `Classical.choice`, `Quot.sound`.

| Lean name | What it states | Use in the paper |
|---|---|---|
| `fbBP sx sy x y` | black-peg answer: number of positions where the question (x, y) equals the secret (sx, sy) | the feedback of the black-peg AB game with two pegs |
| `stepBP c x y b` | the next question, computed only from the last question (x, y) and its answer b | the size-one memory rule |
| `winsWithin c sx sy x y fuel` | asking (x, y) and then following `stepBP` hits the secret within `fuel` questions | "the strategy wins within fuel questions" |
| `ab_bp_2c_stateless_wins_in_c` | for all `c ≥ 3` and all `sx, sy < c` with `sx ≠ sy`: `winsWithin c sx sy 0 1 c = true` | upper bound: c questions suffice with size-one memory, for every c ≥ 3 |
| `two_distinct_pairs_exist` | from two distinct candidates in each slot one can form two distinct secrets with distinct colours | the counting lemma inside the lower-bound argument |

Not in the formal statement: (1) that every question produced by `stepBP` has two distinct colours below c; (2) the adversary argument that c questions are necessary (claim C3, hand proof). The formal claim C4 is the upper-bound statement in the table only.

STATUS: COMPLETE
