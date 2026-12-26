# Reproduce

| Step | Command | Needs | Time |
| --- | --- | --- | --- |
| Light check | `python3 -B verify.py quick` | Python 3.11+ | seconds |
| Lean witnesses (114) | `python3 -B verify.py lean` | Lean 4.35.0 | about 5–13 min per check, machine-dependent |
| Lean bridge (witnesses ⇒ resolving lists) | `lean --root=. FourFactorBridge.lean` (after building `FourFactorWitnesses.olean` and `FourFactorFormal.olean` in `lean/`) | Lean 4.35.0 | about 5–13 min per check, machine-dependent |
| f(3,3,3,6) ≥ 6, direct exhaustive check (531,441 normalised five-question lists) | `c++ -O2 -std=c++17 code/verify_3336.cpp -o verify_3336 && ./verify_3336` | C++17 compiler | under a second |
| Direct f(3,3,4,5) lower bound (3,312,576 normalized five-question lists) | `c++ -O2 -std=c++17 code/verify_3345_columns.cpp -o verify_3345_columns && ./verify_3345_columns` | C++17 compiler | seconds |
| One retained DRAT proof | `python3 -B verify.py drat --cert-dir /path/to/retained-proof-files --case 3_3_4_7_m5` | proof files | minutes |
| Remark 8, (4,4,5,7) 3-separation exhaustion | `python3 -B verify.py remark8` | Python 3.11+ | under a minute on the test machine |
| Rebuild a recorded full-resolution CNF and check its SHA-256 | `python3 -B verify.py regen --case 4_4_4_5_m6` | Python 3.11+ | seconds to a minute per case |

The quick check includes the 30 Appendix C resolving lists, seven 3-separating lists and three nine-question upper-bound witnesses for open cells. CNF regeneration checks the input digest, while proof replay checks unsatisfiability. The retained DRAT check requires the exact CNF/DRAT pair listed in `drat/retained.json`.
The run that accompanies this package is in `RUN_RECORD.md`; a step not run there is SKIPPED, not PASS.
