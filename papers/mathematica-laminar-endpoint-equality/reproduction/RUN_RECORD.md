# Run record — version 1.0.0, 4 December 2026

Fresh unpack of `mathematica-laminar-endpoint-equality-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 8/8 OK; the file set equals the list |
| C1 verification/EndpointArithmetic.lean | PASS | 0.2 s | 'endpoint_opposite_colors' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/endpoint_packing.py | PASS | 0.0 s | PASS: t=8, 34 vertices, two specified crossing endpoint cuts |
| C3 verification/endpoint_verify.py | PASS | 4.2 s | SUMMARY: graphs=32768 packed=4608 cuts=14160 crossings=0 |
| tectonic main.tex | PASS |  | 0 warnings, 5 pages |
