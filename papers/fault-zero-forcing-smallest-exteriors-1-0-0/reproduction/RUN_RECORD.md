# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `fault-zero-forcing-smallest-exteriors-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 27/27 OK; the file set equals the list |
| C1 verification/verify.py | PASS | 40.6 s | PY k=3 ext=8 r=7 forts=51 Z=12 PASS |
| C2 verification/verify.py | PASS | 41.0 s | C n=7 t=4 r=6 vs 7: canonical exteriors 13128, differences 0 PASS |
| C3 verification/verify.py | PASS | 42.6 s | PY k=4 ext=10 r=9 forts=111 Z=16 PASS |
| C5 verification/verify_c5.py | PASS | 186.9 s | C5 n=8 ext internal_canon=156 graphs=1277952 pruned=1264172 inf=0 same=13780 differences 0 PASS |
| tectonic main.tex | PASS |  | 0 warnings, 6 pages |
