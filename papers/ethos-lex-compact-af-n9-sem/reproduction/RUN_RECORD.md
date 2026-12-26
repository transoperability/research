# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `ethos-lex-compact-af-n9-sem-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 proof_files/CompactAFN9Sem.lean | PASS | 9.6 s | 'CompactAFN9Sem.f_na9_non_analytic' depends on axioms: [propext] |
| C1 certificates/compact_af_n9_sem_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| C2 proof_files/CompactAFN9Sem.lean | PASS | 6.9 s | 'CompactAFN9Sem.f_na9_non_analytic' depends on axioms: [propext] |
| C2 verification/verify_compact_af_n9_sem.py | PASS | 40.3 s | N9_SEM_VERIFIED lrat_proofs=4 lrat_steps=454951 posctrl=3/3 negctrl=4/4 time=40.14s |
| C2 certificates/compact_af_n9_sem_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
