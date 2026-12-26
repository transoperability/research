# Undirected XOR Boolean networks with degrees of one parity are not controllable from one scalar input

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Version: 1.0.2 (15 December 2026; base published v1.0.1: doi:10.5281/zenodo.24976375)

## Contents

- `paper/main.pdf` — compiled paper (10 pages, Version 1.0.2).
- `paper/main.tex` — LaTeX source (extracts `xor-rank.py` and `xor-smith.py` when compiled).
- `certificates/r2_vita_xor_bn.py`
- `certificates/verify_symplectic_cert.py`
- `raw/vita_5reg_out.txt`
- `raw/vita_sym_out.txt`
- `verification/replay_dense_krylov_20261201.py`
- `verification/verify_binary_input_bound.py`
- `verification/verify_vita_witnesses.py`
- `witnesses/vita_5_5_witnesses.json`

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS` (or `shasum -a 256 -c SHA256SUMS`)
- `python3 -I -B verification/verify_binary_input_bound.py`
- `PYTHONPATH=. python3 -B certificates/verify_symplectic_cert.py`
- `python3 -I -B verification/verify_vita_witnesses.py`
- `python3 -I -B verification/replay_dense_krylov_20261201.py`

This archive accompanies version 1.0.2 of the paper, https://doi.org/10.5281/zenodo.25213661.
