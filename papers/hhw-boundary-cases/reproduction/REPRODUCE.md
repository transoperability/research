# Reproduce

| Step | Command | Needs |
| --- | --- | --- |
| Full portable suite (manifest, inclusion-exclusion, `d=8` covers, `d=5,6` premises, small bases) | `python3 -I -B verify.py` (identical under `python3 -I -B -O verify.py`) | Python 3.11+, NumPy >= 2.0 |
| Standalone inclusion-exclusion check | `python3 -I -B verify_inclusion_exclusion.py` | Python 3.11+ |
| Standalone small base bounds (C++17) | `g++ -O3 -std=c++17 premises/verify_small_bases.cpp -o /tmp/vsb && /tmp/vsb` | C++17 compiler |
| Standalone `d=7` DAG check (C++17) | `g++ -O3 -std=c++17 hhw7/consume_dag_v02.cpp -o /tmp/cdag && /tmp/cdag` | C++17 compiler |
| Standalone `d=8` stream checker self-test (C++17) | `g++ -O3 -std=c++17 hhw8/stream_check_v04.cpp -o /tmp/sc04 && /tmp/sc04` | C++17 compiler |
| Lean | `cd lean && lean HHWBoundary.lean` | Lean 4.35.0 |

See [the evidence inventory](hhw8/COMPANION.md) for the correspondence among the paper, root covers, separate inputs and verifiers.
