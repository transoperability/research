# Remembering only the last question: size-one memory Mastermind and the price of forgetting — version 1.0.2 (29 November 2026)

Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea

Read [the paper](paper/main.pdf) and [the one-page weighted policy audit](paper/Policy_Audit.pdf). The [claim map](VERIFY_MAP.md) links the exact statements to executable witnesses, reductions, and companion proofs.

From a fresh extraction, use Python 3.12.13 or a compatible Python 3.11+ interpreter, with assertions enabled.

```sh
python3 -B verify.py quick
python3 -B verify.py full
python3 -B verify.py lean
```

The first command checks package hashes, the eight newest-pair witnesses, the 64-secret weighted collision and recovery, and classic and weighted average-cost examples. The second adds exhaustive posterior-DAG audits, 87 published-table witness checks, 327,015 replays for 5 through 17 colours and the check of the induction facts on those tables; the b(6,5), two-peg average and binary checks below are separate commands. The all-colours theorem uses the written induction and finite checks of its inputs. The third command builds with Lean 4.35.0 in a new directory, checks all eight upper witnesses, and prints the axioms. These checks use `native_decide`, so they depend on Lean's compiler evaluation in addition to the core axioms listed in the output. The Python replay implements scores from the game rules independently.

The fixed-opening 4×4 CNF/DRAT pair is unchanged from [version 1.0.0](https://doi.org/10.5281/zenodo.24558404). See [companion access and replay](first_question/COMPANION.md) for the archive names, file hashes and scope. The static lower-bound companions in `static/` include CNF/DRAT files and encoder source. The proof of the unrestricted (6,5) lower bound takes `numpy`, tested with the version in [REPLAY_NOTES.md](REPLAY_NOTES.md). To reproduce it:

```sh
(cd blackpeg65 && python3 -B replay.py bfs9.txt last_pair.json && python3 -B check_lower.py)
(cd two_peg_average && python3 -B replay_tables.py)
c++ -O3 -std=c++17 binary/check_certificate.cpp -o check_certificate
./check_certificate 10 7 < binary/proof_10_q7.txt
gzip -dc binary/proof_13_q8.txt.gz | ./check_certificate 13 8
python3 -B binary/independent_search.py 9 6
python3 -B binary/independent_search.py 11 7
```

The optional binary exact-search commands use pynauty 2.8.8.1. A check of the SHA-256 manifest identifies bytes. Mathematical validity also depends on the raw-rules replay and the arguments linking a decision encoding to the paper.
