# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `anthropos-metric-distortion-m4-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 15/15 OK; the file set equals the list |
| C1 verification/verify_m4_distortion.py | PASS | 0.9 s | M4_DISTORTION_VERIFIED gamma=29/10 farkas_cores=4779 lrat_steps=5407 posctrl=2/2 negctrl=3/3 time=0.66s |
| C1 certificates/m4_distortion_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| C1 proof_files/M4Distortion.lean | PASS | 10.9 s | 'M4Distortion.m3_ray7_bound_tabC' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_m4_distortion.py | PASS | 1.0 s | M4_DISTORTION_VERIFIED gamma=29/10 farkas_cores=4779 lrat_steps=5407 posctrl=2/2 negctrl=3/3 time=0.68s |
| C2 proof_files/M4Distortion.lean | PASS | 10.2 s | 'M4Distortion.c1_veto_bound_poly' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 certificates/m4_distortion_proof.md | PASS | 0.0 s | CERT_DOC_OK |
| tectonic main.tex | PASS |  | 0 warnings, 7 pages |
