# Run record — version 1.0.1, 3 December 2026

Fresh unpack of `ethos-lex-compact-af-stg7-1.0.1.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 16/16 OK; the file set equals the list |
| C1 verification/verify_compact_af_stg7.py | PASS | 0.5 s | COMPACT_AF_STG7_VERIFIED n1_4_afs=4165 g6_orbit=120 lrat_proofs=6 lrat_steps=20112 f_stg7_b=OK f_stg7_a=OK negctrl=5/5 t |
| C1 proof_files/CompactAFStg7.lean | PASS | 1.2 s | 's7b_impossible_stb_for_any_af' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C1 certificates/compact_af_stg7_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| C2 verification/verify_compact_af_stg7.py | PASS | 0.5 s | COMPACT_AF_STG7_VERIFIED n1_4_afs=4165 g6_orbit=120 lrat_proofs=6 lrat_steps=20112 f_stg7_b=OK f_stg7_a=OK negctrl=5/5 t |
| C2 proof_files/CompactAFStg7.lean | PASS | 1.2 s | 's7a_impossible_stb_for_any_af' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C3 certificates/compact_af_stg7_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
