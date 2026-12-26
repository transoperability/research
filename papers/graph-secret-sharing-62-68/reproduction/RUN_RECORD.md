# Run record — version 1.0.0, 5 December 2026

Fresh unpack of `graph-secret-sharing-62-68-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/verify.py | PASS | 0.1 s | DS-62 7/4 7/4 PASS |
| C1 certificates/GraphEntropyDual.lean | PASS | 24.0 s | 'GraphEntropyDual.dual68' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify.py | PASS | 0.1 s | DS-68 7/4 7/4 PASS |
| tectonic main.tex | PASS |  | 0 warnings, 3 pages |
