# Run record — version 1.0.2, 16 December 2026

Local verification in the `v1.0.2` build directory (prior to final `SHA256SUMS` sealing):

| Step | Result | Notes / Last line |
| --- | --- | --- |
| `python3 -I -B verification/verify_polygon_cutoff.py` vs `-I -B -O` | PASS | 0-byte diff; `VERIFIED_OK ge79=77 sub79=26 positive_checks=2/2 strict13_6=True drat_certs=2/2 boundary_checks=4/4` |
| `python3 -I -B verification/verify_boundary_78_79.py` vs `-I -B -O` | PASS | 0-byte diff; `BOUNDARY_78_79_PASS max3_u80=1725 D3_78=-62 max2_u80=1599 D2_78=-566 D3_77=104 D3_79=874 positive=2/2 sharpness=2/2 negative=3/3` |
| `python3 -I -B verification/check_strict_cover_encoding.py` vs `-I -B -O` | PASS | 0-byte diff; `STRICT_COVER_CNF_MATCH order=19 size=7 vars=370 clauses=1000` and `order=23 size=8 vars=516 clauses=1393` |
| `pdflatex -interaction=nonstopmode paper/main.tex` (x2) | PASS | 11 pages, `pdfinfo` Title & Author & Keywords verified |
| `verification/PolygonCutoffBounds.lean` | UNCHANGED | Unchanged from v1.0.0/v1.0.1 (`lean` not installed in local sandbox) |
| `certificates/sc_19_7.drat`, `certificates/sc_23_8.drat` | UNCHANGED | Unchanged from v1.0.0/v1.0.1 (`drat-trim` not installed in local sandbox) |
