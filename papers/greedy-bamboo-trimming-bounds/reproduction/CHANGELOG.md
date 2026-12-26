# Changelog

## Version 1.1.1 (December 2026)

Targeted verification and exposition refinements on Version 1.1.0 (`doi:10.5281/zenodo.25628755`):

- **Verifier CLI guard:** `check_staircase_independent.py` now rejects unexpected command-line arguments (e.g., `--bogus`) with exit code `2`, while preserving byte-identical stdout (`CHECKS 25 PASSED 25 FAILED 0`) on no-argument runs under both standard and `-O` modes.
- **Exact prior-report precision:** Stated the unrefereed GitHub issue #276 claimed lower bound at full rational precision ($75{,}600/36{,}293 pprox 2.08305$, presented as hand results pending formalization).
- **Scoped witness claim:** Qualified the `inst23` ($n = 23$) claim in the Abstract and Introduction to the smallest such instance found in our 2026-12-25 search covering arXiv, GitHub issue records, and citing work.
- **Exposition, figures, and metadata:** Defined $b_0$ and $c(	au)$ inline for the Section 3 telescoping inequality; added numerical tightness values for $(S-2, 1, 1)$ at $S = 10$ ($1.60$) and $S = 100$ ($1.96$) plus the $n = 3$, $S \le 60$ lattice maximum ($116/60 = 29/15 pprox 1.93333$); added Figure 2 (`fig_inst23_window.pdf`) and Table 2 (bounded small-$n$ exact search grid); restricted `pdfkeywords` to mathematical terms; and standardized the archive checksum manifest filename to `SHA256SUMS.txt`.

## Version 1.1.0 (December 2026)

1.1.0 (`doi:10.5281/zenodo.25628755`) corrects one sentence and one proof step of 1.0.0, and adds stronger instances and Lean 4 formalization:

- **Higher lower bound:** Added `k6` ($n = 5903$, exact infinite-horizon backlog $67{,}437/30{,}931 pprox 2.18024$ at $t = 40{,}583$, verified by cycle closure under both tie rules) and `k5` ($n = 2729$, exact backlog $306{,}625/141{,}252 pprox 2.17077$), improving on Version 1.0.0's $2.16946$.
- **Smaller witness above 2.076 and exact backlogs:** Added `inst23` ($n = 23$, exact backlog $11{,}820/5679 = 3940/1893 pprox 2.08135 > 2.076$) and `inst18` ($n = 18$, exact backlog $5420/2655 = 1084/531 pprox 2.04143$), both checked in Lean 4, and certified exact infinite-horizon backlogs by cycle closure for Version 1.0.0's $n = 10$ ($12{,}800/6331$) and $n = 7454$ ($8{,}284{,}995/3{,}818{,}921$) instances.
- **Formal $n \le 3$ optimality:** Replaced the Version 1.0.0 hand proof (fixing the erroneous $t = 1$ parenthetical in its $k = 3$ case by arguing directly from $t = 0$) with a complete formal proof in `BambooGreedySlingshot.lean` (`T02`--`T04`); $4 \le n^* \le 10$ is unchanged.
- **Literature correction:** Replaced Version 1.0.0's statement that no follow-up was found with citations to two unrefereed GitHub issues dated 2026-12-24 (`the-omega-institute/trureturing-research` #276 and #292); our values exceed both.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25622565`): $n = 7454$ ($2.16946$), $n = 1538$ ($2.15304$), $n = 10$ ($2.02180$), $n = 12$ ($2.00530$), $n = 1128$ ($L = 3$, $2.07105$), and hand proof for $n \le 3$.
