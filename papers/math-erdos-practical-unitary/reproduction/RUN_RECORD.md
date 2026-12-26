# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `math-erdos-practical-unitary-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/PracticalUnitaryErdos.lean | PASS | 0.2 s | 'PracticalUnitaryErdos.stewart_unitary_full_cover' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_practical_unitary_20261202.py | PASS | 0.2 s | VERIFIED_MATH_PRACTICAL_UNITARY checks=32 fails=0 posctrl=4 negctrl=4 campbell30=30/30 uprac300=8 syl_fstar=[1, 2, 4, 8] |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
