# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `musica-orbit-cover-nonaffine-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/OrbitCoverNonAffine.lean | PASS | 2.7 s | 'OrbitCoverNonAffine.odd_primitive_n27_k5' depends on axioms: [propext] |
| C2 verification/verify_orbit_cover_nonaffine.py | PASS | 1.8 s | VERIFIED_MUSICA_ORBIT_COVER checks=51 fails=0 min_n=16 small_hits=0 n16_k5=2 n16_k7=5 odd_cubes=4 |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
