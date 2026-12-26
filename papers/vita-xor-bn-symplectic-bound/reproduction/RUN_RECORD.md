# Run record — version 1.0.2, 15 December 2026

The original checks below were made on 13 December 2026. The published edition corrects the companion citation and uses Tectonic for its final build. The same four suites were checked in normal and optimized modes with matching outputs.

| Step | Result | Mode / Notes | Last line |
| --- | --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | Fresh unpack; file set equals manifest | 14/14 OK |
| `python3 -I -B verification/verify_binary_input_bound.py` | PASS | 0-diff vs `-I -B -O`; 131,262 pairs (n=3..6) | `ALL_BINARY_INPUT_BOUNDS_VERIFIED` |
| `PYTHONPATH=. python3 -B certificates/verify_symplectic_cert.py` | PASS | 0-diff vs `-B -O` | `VITA_SYMPLECTIC_CERT_PASS: paired V0 invariant factors & u_min>=2 verified across all families` |
| `python3 -I -B verification/verify_vita_witnesses.py` | PASS | 0-diff vs `-I -B -O` | `VITA_WITNESSES_PASS: 20 explicit 1-node controllable 5-5-XOR-BNs (n=6..25) verified` |
| `python3 -I -B verification/replay_dense_krylov_20261201.py` | PASS | 0-diff vs `-I -B -O` | `VITA_DENSE_PASS: 20 orders, exact full Krylov rank over F_2` |
| `pdflatex main.tex` (x2) | PASS | 0 warnings, 0 overfulls, 10 pages | Byte-identical PDF inside and outside ZIP |
