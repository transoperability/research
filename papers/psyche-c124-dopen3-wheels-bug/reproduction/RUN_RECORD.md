# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `psyche-c124-dopen3-wheels-bug-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/PsycheDopen3Soundness.lean | PASS | 0.4 s | 'three_cone_crossing_left' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_psyche_dopen3.py | PASS | 0.2 s | PSYCHE DOPEN3 & WHEELS VERIFIED (-O IMMUNE): c124_3d=(w=10,f=53,leaves=240) c4sub_3d=(w=8,f=7,leaves=41) wire_wheels=31/ |
| C2 verification/PsycheDopen3Soundness.lean | PASS | 0.4 s | 'wire_wheel_distinct_spokes' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_psyche_dopen3.py | PASS | 0.2 s | PSYCHE DOPEN3 & WHEELS VERIFIED (-O IMMUNE): c124_3d=(w=10,f=53,leaves=240) c4sub_3d=(w=8,f=7,leaves=41) wire_wheels=31/ |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
