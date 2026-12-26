# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `historia-fragmentary-stemma-helly-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 18/18 OK; the file set equals the list |
| C1 verification/FragmentaryStemmaHelly.lean | PASS | 0.7 s | 'FragmentaryStemma.cascade_unsat' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_stemma_helly.py | PASS | 2.9 s | HISTORIA STEMMA HELLY VERIFIED (-O IMMUNE): rooted_n4=22/92/0 rooted_n5=105/7900/14490/0 unrooted_n5=25/200/0 unrooted_n |
| C2 verification/FragmentaryStemmaHelly.lean | PASS | 0.9 s | 'FragmentaryStemma.unrooted_cascade_unsat' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_stemma_helly.py | PASS | 3.0 s | HISTORIA STEMMA HELLY VERIFIED (-O IMMUNE): rooted_n4=22/92/0 rooted_n5=105/7900/14490/0 unrooted_n5=25/200/0 unrooted_n |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
