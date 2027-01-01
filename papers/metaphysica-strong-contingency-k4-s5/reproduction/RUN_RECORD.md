# Run record — version 1.0.3, 14 December 2026

Replay from the root of the archive.

| Step | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | All 12 archive files verified |
| `python3 -I -B verification/verify_strong_contingency_20261202.py` | PASS | `STRONGCONT_PASS checks=36 fails=0 k4_ir_n4=355 s5_ir_n4=15 seps=5 positive_controls=4 negative_controls=4` (0-byte diff vs `-I -B -O`) |
| `python3 -I -B verification/verify_minimality_and_eucl_20261213.py` | PASS | `MINIMALITY_EUCL_PASS checks=32 fails=0 k5_eucl_185=True k4_a5eucl_n4=True min_orders=(5,4,4,3,3)` (0-byte diff vs `-I -B -O`) |
| `python3 -I -B verification/verify_n5_s5_and_bimodal_20261214.py` | PASS | `N5_S5_BIMODAL_PASS checks=12 fails=0 s5_n5=52 bimodal_box_sep=True bimodal_delta_sep=True` (0-byte diff vs `-I -B -O`) |
| `pdflatex paper/main.tex` (2 passes) | PASS | `12 pages`, `0` errors, `0` warnings, `0` overfull boxes |

## Release verification, 15 December 2026
Python replay with and without optimization produced identical output. The final PDF was compiled with Tectonic. The manifest covers every file except itself.
