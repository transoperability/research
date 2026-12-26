# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `cayley-sample-complexity-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/CayleySampleComplexity.lean | PASS | 0.2 s | 'kernel_trivial_from_image_gt_half' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_cayley_completion_20261203.py | PASS | 0.1 s | VERIFIED_CAYLEY_SAMPLE_COMPLEXITY checks=12 fails=0 z3=12 z4=432 v4=144 z5=17280 dmin3=6 dmin4_cross=4 dmin5=10 dmin4_c4 |
| C5 verification/verify_klein_intercalates_20261203.py | PASS | 0.0 s | KLEIN_INTERCALATES checks=5 fails=0 count=12 distinct=12 dmin=4 z4_isotopes=12 pairs=66 disjoint=18 meet1=48 meet2=0 uni |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
