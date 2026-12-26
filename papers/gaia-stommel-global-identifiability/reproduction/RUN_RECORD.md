# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `gaia-stommel-global-identifiability-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/StommelNonsmoothIdentifiability.lean | PASS | 0.3 s | 'stommel_differential_elimination_universal' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_stommel_identifiability_20261203.py | PASS | 0.2 s | VERIFIED_GAIA_STOMMEL checks=13 fails=0 detA=-2147/28800 detB=-5274997/414720 |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
