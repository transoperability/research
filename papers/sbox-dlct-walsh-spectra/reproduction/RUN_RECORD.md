# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `sbox-dlct-walsh-spectra-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/verify_sbox_dlct_walsh.py | PASS | 0.1 s | SBOX_DLCT_CERT_PASS count=5 aes_lu=32 aes_dlu=16 negctrl=3 time=0.09s |
| C1 verification/indep_sbox_dlct.py | PASS | 3.9 s | INDEP_SBOX_DLCT_DONE all_match=True tiers=3 |
| tectonic main.tex | PASS |  | 0 warnings, 6 pages |
