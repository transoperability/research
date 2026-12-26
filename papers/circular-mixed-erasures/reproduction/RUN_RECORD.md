# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `circular-mixed-erasures-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/verify.py | PASS | 0.0 s | length 7: 178 prefixes, no circular witness |
| C1 verification/verify_normalized.py | PASS | 5.8 s | r=6: length-12 witness PASS; no path prefix of length 13 |
| tectonic main.tex | PASS |  | 0 warnings, 3 pages |
