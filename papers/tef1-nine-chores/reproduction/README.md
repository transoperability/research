# Nine chores are necessary for TEF1 nonexistence and unbounded approximation with three agents

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, temporal fair division, indivisible chores, TEF1

- `paper/main.pdf` — the paper.
- `certificates/tef1_n3_m4_qflra.smt2`
- `certificates/tef1_n3_m5_qflra.smt2`
- `certificates/tef1_n3_m6_qflra.smt2`
- `certificates/tef1_n3_m7_qflra.smt2`
- `certificates/tef1_n3_m8_qflra.smt2`
- `certificates/tef1_reduction_proof.md`
- `verification/check_tef1_inputs.py`
- `verification/tef1_replay_v1.1.txt`
- `verification/verify_table3_alpha.py`
- `verification/verify_tef1_threshold.py`
- `witnesses/tef1_threshold_witnesses.json`

## Replay

Run from this folder. See RUN_RECORD.md for the tested environment and outputs. The historical transcript uses normalized output labels.

- python3 verification/check_tef1_inputs.py (requires z3-solver)

- `python3 verification/verify_table3_alpha.py` (pure-rational `fractions.Fraction` check of Teh's Table 3 matrix: 4,374/19,683 finite-factor allocations, minimum factor 11/10, 3 attaining sequences)
- `python3 verification/verify_tef1_threshold.py --witnesses` (requires `z3-solver`)
- `python3 verification/verify_tef1_threshold.py --cert certificates/tef1_n3_m8_qflra.smt2` (requires `z3-solver`)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25193486
