# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `alchemica-fullerene-depth-gate1-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/FullereneGate1Theory.lean | PASS | 0.3 s | 'FullereneGate1.leaf_side_budget' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_fullerene_gate1.py | PASS | 29.0 s | ALCHEMICA_GATE1_VERIFIED graphs=43 pairs=90720 uniq_s1=90720 alive=55320 leaf=35400 hex_3conn=9000 exit_inv=6 negctrl=4/ |
| tectonic main.tex | PASS |  | 0 warnings, 12 pages |
