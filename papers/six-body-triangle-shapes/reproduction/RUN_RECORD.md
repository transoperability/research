# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `smale6-no5-no80-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/Smale6TriangleCongruence.lean | PASS | 3.9 s | 'Smale6TriangleCongruence.pHom_transfer_neg' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C1 verification/verify_smale6_no5_no80.py | PASS | 0.1 s | SMALE6 NO5/NO80 VERIFIED (-O IMMUNE): full=(NO.5:1/1,NO.80:1/1) partial=(NO.79:1/2) phom_terms=30 positive_control=3 negctr |
| C2 verification/verify_smale6_no5_no80.py | PASS | 0.1 s | SMALE6 NO5/NO80 VERIFIED (-O IMMUNE): full=(NO.5:1/1,NO.80:1/1) partial=(NO.79:1/2) phom_terms=30 positive_control=3 negctr |
| tectonic main.tex | PASS |  | 0 warnings, 12 pages |

## Release verification, 15 December 2026
The archived Lean source was checked with Lean 4.35.0. Both Python replay modes gave identical output. The checksum manifest covers all files except itself.
