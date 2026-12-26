# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `oikos-hypergraph-ef1-phase-boundary-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/HypergraphEF1.lean | PASS | 0.5 s | 'OikosHypergraphEF1.greedyMatchingEF1_sound' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_hypergraph_ef1.py | PASS | 3.5 s | VERIFIED_OIKOS_HYPERGRAPH_EF1 m3_5=ok ok01=381787/1048576 uniq=85927 min=600 orbits=3(60+360+180) farkas_duals=56/56 h7_ |
| C2 verification/HypergraphEF1.lean | PASS | 0.4 s | 'OikosHypergraphEF1.h7_weighted_separation' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_hypergraph_ef1.py | PASS | 3.5 s | VERIFIED_OIKOS_HYPERGRAPH_EF1 m3_5=ok ok01=381787/1048576 uniq=85927 min=600 orbits=3(60+360+180) farkas_duals=56/56 h7_ |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
