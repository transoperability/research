# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `anthropos-uniform2-hypersimplex-bound-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/Uniform2Hypersimplex.lean | PASS | 0.4 s | 'Uniform2Hypersimplex.hypersimplex_step_invariant' depends on axioms: [propext, Quot.sound] |
| C2 verification/Uniform2Hypersimplex.lean | PASS | 0.4 s | 'Uniform2Hypersimplex.distinct2_unbounded_barrier' depends on axioms: [propext, Quot.sound] |
| C3 verification/verify_uniform2_hypersimplex.py | PASS | 0.1 s | ANTHROPOS_UNIFORM2_HYPERSIMPLEX_PASS mix_instances=40/40 ex1=3/3 bounds=(17137/6000,17753/6000) distinct2_barriers=4/4 p |
| tectonic main.tex | PASS |  | 0 warnings, 11 pages |
