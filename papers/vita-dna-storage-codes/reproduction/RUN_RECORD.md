# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `vita-dna-storage-codes-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 proof_files/DnaStorageDS11.lean | PASS | 2.5 s | LEAN_OK |
| C2 verification/verify_dna_storage_v1.py | PASS | 17.4 s | VITA_DNA_STORAGE_PASS q2_n10=15 q3_n7=18 q4_n6=18 fam_q3_8=exact_3q9 z3_n6_8=unsat dt=17.29s |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
