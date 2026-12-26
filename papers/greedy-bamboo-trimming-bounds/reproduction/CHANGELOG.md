# Changelog

## Version 1.1.0 (December 2026)

1.1.0 corrects one sentence and one proof step of 1.0.0, and adds stronger instances and Lean 4 formalization:

- **Higher lower bound:** Added `k6` ($n = 5903$, exact infinite-horizon backlog $67{,}437/30{,}931 \approx 2.18024$ at $t = 40{,}583$, verified by cycle closure under both tie rules) and `k5` ($n = 2729$, exact backlog $306{,}625/141{,}252 \approx 2.17077$), improving on Version 1.0.0's $2.16946$.
- **Smaller witness above 2.076 and exact backlogs:** Added `inst23` ($n = 23$, exact backlog $11{,}820/5679 = 3940/1893 \approx 2.08135 > 2.076$) and `inst18` ($n = 18$, exact backlog $5420/2655 = 1084/531 \approx 2.04143$), both checked in Lean 4, and certified exact infinite-horizon backlogs by cycle closure for Version 1.0.0's $n = 10$ ($12{,}800/6331$) and $n = 7454$ ($8{,}284{,}995/3{,}818{,}921$) instances.
- **Formal $n \le 3$ optimality:** Replaced the Version 1.0.0 hand proof (fixing the erroneous $t = 1$ parenthetical in its $k = 3$ case by arguing directly from $t = 0$) with a complete formal proof in `BambooGreedySlingshot.lean` (`T02`--`T04`); $4 \le n^* \le 10$ is unchanged.
- **Literature correction:** Replaced Version 1.0.0's statement that no follow-up was found with citations to two unrefereed GitHub issues dated 2026-12-24 (`the-omega-institute/trureturing-research` #276 and #292); our values exceed both.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25622565`): $n = 7454$ ($2.16946$), $n = 1538$ ($2.15304$), $n = 10$ ($2.02180$), $n = 12$ ($2.00530$), $n = 1128$ ($L = 3$, $2.07105$), and hand proof for $n \le 3$.
