# Two-peg black-white Mastermind: does size-one memory reach the average optimum?

- Reference value: the Chen–Lin formula, proved by Peczarski (arXiv:1808.03849). For n ≥ 3 the total is (8n³+51n²−74n+48)/24 (n even) and (8n³+51n²−80n+69)/24 (n odd).
- Method: `mm2_size1_avg.py` (exact dynamic programming plus a backtracking search over optimal choices only, in the model next = g(q,a)). The full-memory optimum is recomputed by DP and compared with the formula; then a size-one table attaining the same total is searched. The tables are `strategy_size1_avg_2_n.json`.
- Independent replay: `replay_tables.py` (does not import the search code; follows the table by the key (q,a) only).
- Tables for n = 15..24: built from an optimal skeleton by assigning questions so that no (question, answer) key is reached twice (generator not included; the tables themselves are the evidence).
- Result [numerical, finite]: `replay_tables.py` replays all 22 tables, n = 3..24, on every secret; each total equals the formula. For n ≤ 14 the full-memory optimum was also recomputed by DP.
- Remark: the worst case of these average-optimal tables is ⌊n/2⌋+3 for odd n, one more than the worst-case optimum ⌊n/2⌋+2. Whether both can be attained at once is a separate question.
- Contrast: on the weighted three-peg four-colour board (646/647), size-one memory loses on average; on the uniform two-peg boards it does not (n ≤ 24 checked).
- Novelty: unknown. Jäger and Peczarski treated the worst case only. A theorem for all n would need the table rule turned into an inductive construction.
