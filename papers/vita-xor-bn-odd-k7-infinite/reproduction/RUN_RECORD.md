# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `vita-xor-bn-odd-k7-infinite-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/verify_vita_odd_k7.py | PASS | 0.7 s | ODD_K7_VERIFIED nilp_checks=14 k7_odd_n=95_15..203 gcd41=433 gcd43=6039 det29=EXACT negctrl=4/4 time=0.60s |
| C1 proof_files/VitaXorBnOddK7.lean | PASS | 0.6 s | 'VitaXorBnOddK7.m0_sq_eq_p2_universal' depends on axioms: [propext, Quot.sound] |
| C1 certificates/vita_odd_k7_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| C2 verification/verify_vita_odd_k7.py | PASS | 0.7 s | ODD_K7_VERIFIED nilp_checks=14 k7_odd_n=95_15..203 gcd41=433 gcd43=6039 det29=EXACT negctrl=4/4 time=0.59s |
| C2 proof_files/VitaXorBnOddK7.lean | PASS | 0.6 s | 'VitaXorBnOddK7.k7_4t3_period_safe' depends on axioms: [propext] |
| C3 certificates/vita_odd_k7_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
