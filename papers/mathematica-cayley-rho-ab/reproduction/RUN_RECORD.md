# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `mathematica-cayley-rho-ab-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/CayleyRhoBounds.lean | PASS | 0.7 s | 'cert_Bp_Z2xZ16_d7' depends on axioms: [propext] |
| C1 verification/verify_cayley_rho.py | PASS | 6.7 s | VERIFIED_OK Bp_deg7=Z2xZ16 H_deg7=Z42 hnf_d3_6_bp=0 hnf_d3_6_h=0 posctrl=2/2 gt_bp=True negctrl=4/4 graph_inputs=2/2 ek= |
| C2 verification/CayleyRhoBounds.lean | PASS | 1.5 s | 'cert_H_Z42_d7' depends on axioms: [propext] |
| C2 verification/verify_cayley_rho.py | PASS | 6.8 s | VERIFIED_OK Bp_deg7=Z2xZ16 H_deg7=Z42 hnf_d3_6_bp=0 hnf_d3_6_h=0 posctrl=2/2 gt_bp=True negctrl=4/4 graph_inputs=2/2 ek= |
| C3 verification/CayleyRhoBounds.lean | PASS | 0.8 s | 'ek_floor_d7_cubic' depends on axioms: [propext, Quot.sound] |
| tectonic main.tex | PASS |  | 0 warnings, 6 pages |
