# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `separable-kernel-overlap-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 7/7 OK; the file set equals the list |
| C1 verification/Overlap.lean | PASS | 0.9 s | 'TensorOverlap.exceptional_factor' depends on axioms: [propext, Quot.sound] |
| C2 verification/check_overlap.py | PASS | 0.9 s | TENSOR_OVERLAP_PASS cases=15625 strict=1 coupled=1 |
| tectonic main.tex | PASS |  | 0 warnings, 2 pages |
