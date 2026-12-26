# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `rtd-vcd2-small-domains-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 20/20 OK; the file set equals the list |
| C1 verification/check_rtd_small.py | PASS | 0.5 s | RTD_SMALL_OK regenerated=5 replayed=n4,n5,n6 logged=n7 drat;248 drat+cake_lpr |
| C2 verification/check_rtd_small.py | PASS | 0.5 s | RTD_SMALL_OK regenerated=5 replayed=n4,n5,n6 logged=n7 drat;248 drat+cake_lpr |
| C2 certificates/p36_n4.drat | PASS | 0.0 s | s VERIFIED |
| C2 certificates/p36_n5.drat | PASS | 0.0 s | s VERIFIED |
| C2 certificates/p36_n6.drat | PASS | 0.3 s | s VERIFIED |
| C3 verification/check_rtd_small.py | PASS | 0.5 s | RTD_SMALL_OK regenerated=5 replayed=n4,n5,n6 logged=n7 drat;248 drat+cake_lpr |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
