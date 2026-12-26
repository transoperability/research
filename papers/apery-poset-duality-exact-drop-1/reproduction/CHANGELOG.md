# Changelog

## 1.0.2

Post-release review corrections applied to version 1.0.1 (`doi:10.5281/zenodo.25511138`; version 1.0.0 `doi:10.5281/zenodo.25457758`; concept `doi:10.5281/zenodo.25457757`):

- **Table 1, row 4 (Section 3, regime split for $e - t \ge 3$)**: Split the previous row `Irreducible (t in {1,2}, e - t >= 3): 13` into `Irreducible (symmetric or pseudo-symmetric, e - t >= 3): 10` (min drop `3`, theory bound `3`) and `Reducible (t = 2, e - t >= 3): 3` (min drop `3`, theory bound `>= 2` by Corollary 2.2, witness `<7,8,9,10,11>`). The three excluded semigroups `<7,8,9,11,12>` (`PF = {10,13}`), `<7,8,9,10,12>` (`PF = {11,13}`), and `<7,8,9,10,11>` (`PF = {12,13}`) have odd $g_F = 13$ and type $t = 2$, so they are reducible rather than pseudo-symmetric. Updated the Table 1 caption to note that the last three rows are overlapping sub-regimes with $e - t \ge 3$, and replaced `$t \in \{1, 2\}$` with `irreducible semigroups` (or `symmetric and pseudo-symmetric`) in equation (3), Section 3, and the Figure 1 caption. Replaced `(reducible, t >= 3)` with `(reducible)` in the abstract and introduction.
- **Abstract wording (fourth sentence)**: Replaced `Here we resolve the general (reducible, t >= 3) regime and uncover two contrasting phenomena.` with `Here we turn to the general (reducible) regime and prove two contrasting results.`
- **Minor clarifications**: Changed `starting at (e, t) = (7, 4)` to `already at (e, t) = (7, 4)` in the introduction, and stated $e(S(a)) \ge 2$ explicitly in Corollary 2.2.
- **Metadata and author block**: Updated version to `1.0.2`, added `www.transoperability.org` to the PDF author block, set DOI placeholder `doi:10.5281/zenodo.25546716`, and explicitly labelled the previous public version (`1.0.1`), version `1.0.0`, and concept DOI.
- **Unchanged artifacts**: `verify_gendroprigid.py` and `fig_gendroprigid.pdf` are unchanged byte-for-byte from version 1.0.1.

## 1.0.1

Post-release review corrections applied to version 1.0.0 (`doi:10.5281/zenodo.25457758`):

- **Table 1 (Section 3, regime counts)**: Corrected the mislabelled regime rows across all $379$ primitive numerical semigroups with $g_F \le 14$: partitioned into $\min \Delta_{a_k} = 1$ ($162$), $e = t + 1$ with $\min \Delta_{a_k} \ge 2$ ($145$), and $e \neq t + 1$ ($72$) summing to $379$; updated overlapping sub-regimes to Irreducible ($t \in \{1,2\}, e - t \ge 3$: $13$, $\min \Delta = 3$, removing undefined label `P_e`) and Reducible ($t \ge 3, e - t \ge 3$: $11$, $\min \Delta = 2$ attained only by $S_4$ while the other $10$ have $3$). Clarified the meaning of the `Obs. min` column. All theorems, Corollary 2.2, Remark 2.3 ($162/198/72$), census total ($379/2180$), and Open Question 1 remain unchanged.
- **Section 5 (verification scope note)**: Clarified that `verify_gendroprigid.py` prints the $162/198/379/2180$ totals, whereas the refined sub-regime breakdown in Table 1 comes from independent exact enumeration of the same $g_F \le 14$ census.
- **Metadata, author block, and headings**: Updated version to `1.0.1`, added `www.transoperability.org`, removed the abbreviated keyword from PDF metadata, and separated Acknowledgments and Use of AI tools sections.
- **Unchanged artifacts**: `verify_gendroprigid.py` and `fig_gendroprigid.pdf` are unchanged byte-for-byte from version 1.0.0.
