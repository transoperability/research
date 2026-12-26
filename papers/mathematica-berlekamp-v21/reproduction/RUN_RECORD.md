# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `mathematica-berlekamp-v21-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/BerlekampConstant_v21.lean | PASS | 0.5 s | 'BerlekampConstant_v21.n137_1609_lt_n121_1337' does not depend on any axioms |
| C1 verification/verify_berlekamp_v21.py | PASS | 3.6 s | VERIFIED_OK_V21 lt_1_00451=True peak=(121,1337) n137<=1609 rhs_sum=-10022 elapsed=3.49s |
| C2 verification/BerlekampConstant_v21.lean | PASS | 0.5 s | 'BerlekampConstant_v21.dyadic_tail_lt_121' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_dense_tail.py | PASS | 2.9 s | VERIFIED_OK_DENSE_TAIL H668_704_716_732=ALL_OK n713=19071 n729=19721 n701=18589 dense_290_2000_peak=(293,5037) dyadic_25 |
| C3 verification/BerlekampConstant_v21.lean | PASS | 0.5 s | 'BerlekampConstant_v21.v21_strictly_below_1_00451_and_v20' does not depend on any axioms |
| C3 verification/verify_berlekamp_v21.py | PASS | 3.6 s | VERIFIED_OK_V21 lt_1_00451=True peak=(121,1337) n137<=1609 rhs_sum=-10022 elapsed=3.43s |
| C3 verification/BerlekampConstant_v20.lean | PASS | 1.1 s | 'v20_strictly_below_1_00465_and_v19' does not depend on any axioms |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25422050
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
