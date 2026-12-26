# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `mathematica-capset-c7-285-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/CapsetC7_285.lean | PASS | 1.2 s | 'CapsetC7_285.ag7_s286_hull_separation' does not depend on any axioms |
| C1 verification/verify_capset_c7_285.py | PASS | 14.9 s | [CHECK-3] AG(7,3) s=286 hull: 234 triples -> 224 with L<=0, 1093*L(P_Cr)=156793320>0 -> forces S_10 PASS |
| C2 verification/CapsetC7_285.lean | PASS | 1.4 s | 'CapsetC7_285.universal_cert_285_kills_all_10_triples' does not depend on any axioms |
| C2 verification/verify_capset_c7_285.py | PASS | 15.0 s | ALL CHECKS PASS (0 FAIL, elapsed=14.97s) -> AG(7,3) s=286 ELIMINATED (c_7 <= 285) VERIFIED |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
