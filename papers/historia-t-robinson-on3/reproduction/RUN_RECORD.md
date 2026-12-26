# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `historia-t-robinson-on3-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/TRobinsonON3.lean | PASS | 0.3 s | 'TRobinsonON3.connected_ball_contains_ancestors' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_t_robinson_o_n3.py | PASS | 3.0 s | VERIFIED_HISTORIA_T_ROBINSON checks=492 fails=0 bf480_true=296 exp_k_max_n=51 posctrl=2 negctrl=4 |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
