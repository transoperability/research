# Run record — version 1.0.1, 4 December 2026

Fresh unpack of `vita-rv-network-exp-35-2-1.0.1.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/RvNetworkExp35.lean | PASS | 0.7 s | 'RvNetworkExp35.decoupling_step_strict' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_rv_exp35.py | PASS | 0.1 s | VERIFIED_RV_EXP_35_2 checks=15 fails=0 v34_stars=23 small_box=54 tail_grid=3196 posctrl=5 negctrl=4 n5_ub=45 n16_ub |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
