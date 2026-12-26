# Column restrictions for \texorpdfstring{\(2\times3\) by \(3\times3\) matrix multiplication over \(\F\)

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/gf4_pts_meta.txt`
- `certificates/gf4_trace_rk1.txt.gz`
- `certificates/gf4_trace_rk2.txt.gz`
- `certificates/tensor_rank_233_gf4_proof.md`
- `proof_files/TensorRank233GF4.lean`
- `verification/__pycache__/verify_tensor_rank_233_v1.cpython-312.pyc`
- `verification/mapping_tensor_rank_233.md`
- `verification/verify_tensor_rank_233_v1.py`
- `witnesses/gf4_15term_witness.json`

## Replay

Run from this folder:

- `lean proof_files/TensorRank233GF4.lean`
- `python3 -I verification/verify_tensor_rank_233_v1.py --all`
