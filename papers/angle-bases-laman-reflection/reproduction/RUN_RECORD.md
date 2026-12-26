# Run record — version 1.0.3, 15 December 2026

Fresh verification of `techne-angle-rigidity-1.0.3` after updating `paper/main.tex`, `verification/mapping_techne*.md`, `README.md`, `CHANGELOG.md`, and `CITATION.cff`.

| Step | Result | Notes |
| --- | --- | --- |
| `python3 -I -B verification/check_techne_witnesses_v3.py` | PASS | `assert` checks active; `WITNESS_V3_OK ... pair_sep_triple=(6, 13, 15) pair_sep_diff_count=5/98` |
| `python3 -I -B -O verification/check_techne_witnesses_v3.py` | PASS | Optimized `-O` stdout byte-identical to `-I -B` |
| `PYTHONPATH=verification/scripts python3 verification/scripts/techne_angle_rigidity.py` | PASS | Rational rank `34/34` & 36-angle reflection check |
| `PYTHONPATH=verification/scripts python3 verification/scripts/techne_analytic_k4e.py` | PASS | Fixed 4-angle floating-point check: `{1: 494, 2: 506}` (seed `123`) |
| `PYTHONPATH=verification/scripts python3 verification/scripts/techne_gar_n6.py` (lines 7--52) | PASS | 4 two-triangle choices floating-point check: `891/95` on `986` filtered placements (seed `999`) |
| `pdflatex` (3 passes) | PASS | 0 warnings, 0 errors, 0 overfulls, 10 pages |
| `sha256sum -c SHA256SUMS` | PASS | Clean-room `/tmp` verification of all distributed files |
