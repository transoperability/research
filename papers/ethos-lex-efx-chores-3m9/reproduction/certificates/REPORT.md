# Certificate inventory

The seven-chore result covers all 63 normalized order regimes for three agents. The archive also covers two specified eight-chore prefixes and one nine-chore prefix.

| Inputs | Order regimes | Rational conflicts | DRAT refutations |
| --- | ---: | ---: | ---: |
| Seven chores | 63 | 117,340 | 63 |
| Eight and nine chores | 3 | 13,453 | 3 |

The verifier rebuilds each formula from its selected allocations, comparison variables and exact rational conflicts. It checks the comparison-variable bijection and runs Kissat and drat-trim on the formula. The Lean file checks the finite coverage implications, their count, and the integer form of the final Farkas contradiction. The paper gives the reduction over nonnegative real costs.

From the directory that contains this file's parent folder, run `shasum -a 256 -c witnesses/SHA256SUMS`, then use the replay commands in the paper.
