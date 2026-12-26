# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `vita-xor-bn-even-2mod4-infinite-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 proof_files/VitaXorBnEven2Mod4.lean | PASS | 2.2 s | 'VitaXorBnEven2Mod4.even_2mod4_green_sq_universal' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_vita_even_2mod4.py | PASS | 0.2 s | EVEN_2MOD4_VERIFIED nsq=7 ord=341 census=70/70 posctrl=2/2 negctrl=4/4 time=0.15s |
| C1 certificates/vita_even_2mod4_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| C2 verification/verify_vita_even_2mod4.py | PASS | 0.2 s | EVEN_2MOD4_VERIFIED nsq=7 ord=341 census=70/70 posctrl=2/2 negctrl=4/4 time=0.15s |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
