# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `alchemica-bbh-limit-cycle-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/BbhDulacBounds.lean | PASS | 0.2 s | 'BbhDulacBounds.bbh_unscaled_dulac_strict_neg' depends on axioms: [propext, Quot.sound] |
| C1 certificates/bbh_dulac_certificate.json | PASS | 0.2 s | VERIFIED_OK bbh_exact=8 gen_exact=3 fd_max_rel=2.20e-09 rk4_mu=7 posctrl=2/2 negctrl=4/4 |
| C2 verification/BbhDulacBounds.lean | PASS | 0.2 s | 'BbhDulacBounds.generalized_crnt_dulac_strict_neg' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_bbh_limit_cycle.py | PASS | 0.2 s | VERIFIED_OK bbh_exact=8 gen_exact=3 fd_max_rel=2.20e-09 rk4_mu=7 posctrl=2/2 negctrl=4/4 |
| C3 witnesses/bbh_verification_report.json | PASS | 0.2 s | VERIFIED_OK bbh_exact=8 gen_exact=3 fd_max_rel=2.20e-09 rk4_mu=7 posctrl=2/2 negctrl=4/4 |
| C3 verification/verify_bbh_limit_cycle.py | PASS | 0.2 s | VERIFIED_OK bbh_exact=8 gen_exact=3 fd_max_rel=2.20e-09 rk4_mu=7 posctrl=2/2 negctrl=4/4 |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
