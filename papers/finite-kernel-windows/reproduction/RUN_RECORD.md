# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `finite-kernel-windows-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 7/7 OK; the file set equals the list |
| C1 verification/Support.lean | PASS | 1.0 s | 'KernelSupport.entry_pos' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/check_window.py | PASS | 0.8 s | KERNEL_WINDOW_PASS cases=15625 rectangular=1 endpoints=1 zero_column=1 |
| tectonic main.tex | PASS |  | 0 warnings, 2 pages |
