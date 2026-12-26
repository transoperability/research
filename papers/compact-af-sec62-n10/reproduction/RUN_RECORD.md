# Run record — version 1.0.0, 5 December 2026

Fresh unpack of `compact-af-sec62-n10-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 raw/ResidualGate.lean | PASS | 0.7 s | 'ResidualGate.two_triangle_defenders' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C1 raw/C3FreeResidualGate.lean | PASS | 1.1 s | 'ResidualGate.c3free_adm_misses_four_of_no_stb' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 raw/seal_n10_all_drat.py | PASS | reused | REUSED receipt 2026-12-05T04:43:33 (653 s not rerun): ALL 7/7 DRAT s VERIFIED + 2/2 POSCTRL SAT COMPLETE! |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
