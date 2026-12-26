# Reproduce

| Step | Command | Needs |
| --- | --- | --- |
| Light check (hashes, eight witnesses, weighted examples) | `python3 -B verify.py quick` | Python 3.11+ |
| Full check (posterior audits, 87 published-table witnesses, 327,015 replays) | `python3 -B verify.py full` | Python |
| Lean witnesses | `python3 -B verify.py lean` | Lean 4.35.0 |
| All-colours finite inputs | `(cd all_colours && python3 -B verify.py && python3 -B verify.py --replay)` | Python |
| §3 first question (unbounded memory) | `python3 -B first_question/unbounded_minimax.py` | Python |
| All-colours induction facts | `python3 -B all_colours/check_induction.py` | Python |
| b₁(15,2) ≤ 10 | `python3 -B published_tables/verify/check_table.py binary/size_one_15_2_k10.json` | Python |
| b(6,5) | `(cd blackpeg65 && python3 -B replay.py bfs9.txt last_pair.json && python3 -B check_lower.py)` | NumPy |
| Two-peg average | `(cd two_peg_average && python3 -B replay_tables.py)` | Python |
| Binary certificates | see `README.md` | C++17 compiler |

`quick` is the light check. `full` adds the posterior audits, the 87 published-table witnesses, the all-colours replays for 5–17 colours and the induction-fact check; it does not run the Lean, b(6,5), two-peg average or binary checks, which are the separate commands in this table, nor the DRAT companion. `lean` runs only the Lean witnesses. The run that accompanies this package is in `RUN_RECORD.md`; a step not run there is SKIPPED, not PASS.
