# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `techne-ieee39-dae-placement-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 proof_files/Ieee39DaeStructural.lean | PASS | 0.3 s | LEAN_OK |
| C2 verification/verify_ieee39_dae_v1.py | PASS | 20.9 s | TECHNE_IEEE39_DAE_PASS c3=257/257 c3b_st=267/272(def=5) c3b_full=542/542(def=0) empty_def=70 gen5_hits=72 nongen_min=9 d |
| tectonic main.tex | PASS |  | 0 warnings, 14 pages |
