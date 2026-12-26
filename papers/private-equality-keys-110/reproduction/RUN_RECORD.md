# Run record — version 1.0.0, 7 December 2026

Fresh unpack of `private-equality-keys-110-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 8/8 OK; the file set equals the list |
| C1 verification/verify.py | PASS | 0.0 s | PRIVATE_EQUALITY_110_REPLAY_PASS |
| C1 verification/BudgetArithmetic.lean | PASS | 0.3 s | 'PrivateEquality.finiteBudgetSurvivors' does not depend on any axioms |
| C1 verification/check_independent.py | PASS | 0.0 s | PE110_INDEPENDENT_PASS min_cells={13: None, 14: 67, 15: 60, 16: 60, 17: 55, 18: 45, 19: 42} survivors=[(17, 2, 9), (18,  |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
