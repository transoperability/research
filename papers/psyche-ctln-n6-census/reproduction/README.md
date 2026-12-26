# Stable full-support equilibria in three six-vertex nonclique networks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/psyche_ctln_proof.md`
- `proof_files/CtlnN6Census.lean`
- `raw/hurwitz_survivors_874.txt`
- `raw/n6_sieve.log`
- `raw/n6_sieve_survivors.txt`
- `raw/psyche_ctln_n6.cpp`
- `raw/z3_final10_queries.smt2`
- `raw/z3_final10_unsat.log`
- `verification/__pycache__/verify_psyche_ctln_v1.cpython-312.pyc`
- `verification/mapping_psyche_ctln.md`
- `verification/verify_psyche_ctln_v1.py`
- `witnesses/psyche_ctln_n6_witnesses.json`

## Replay

Run from this folder:

- `$HOME/.elan/bin/lean proof_files/CtlnN6Census.lean`
- `python3 -I verification/verify_psyche_ctln_v1.py --all`
