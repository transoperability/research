# Run record — version 1.0.1, 2 December 2026

Fresh unpack of `rmra-15-20-1.0.1.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 142/142 OK; the file set equals the list |
| Base witnesses and small optima | PASS | 2.1 s | PASS |
| Base formula reconstruction | PASS | 0.9 s | 59 CNF files rebuilt from the definition, rows match |
| 19-sensor archived checker outputs | PASS | 2.1 s | N19_CAKE_LPR_OK cubes=720 L=67..86 regenerated=720 verified=720 lrat_bytes=98044229957 |
| 20-sensor boundary enumeration | PASS | 1.8 s | N20_COVER_OK L=73..82 cubes=12436 all UNSAT, witnesses 70-72 survive the cuts |
| 20-sensor exact rational exclusion | PASS | 0.1 s | FOURIER_CUT_OK N=20 excluded L=83..95 (pair bound 95) |
| Base and 20-sensor saved LRAT records | PASS | 0.1 s | 12495 saved verdicts match the proof ledger and checker identities |
| 19-sensor Lean witness | PASS | 0.5 s | OK |
| 20-sensor Lean witness | PASS | 0.6 s | OK |
| Lean partial boundary and Boolean encoding | PASS | 1.8 s | 'RMRA.pairClausesExtend' does not depend on any axioms |
| Independent integer cut and certificate bridge | PASS | 1.5 s | RMRA_C2_RECORD_BRIDGE_PASS n19=720 n20=12436 survivors=12173 fourier_cnf=0 tail=13 |
| Lean integer boundary-cut soundness | PASS | 1.9 s | 'RMRA.C2.n20_L83_to_L95_pythagorean_negative' does not depend on any axioms |
| tectonic main.tex | PASS |  | 0 warnings, 14 pages |
