# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `asymmetric-stop-loss-contact-formulas-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 8/8 OK; the file set equals the list |
| C1 verification/verify_boss01_asymmetric_frontier.py | PASS | 0.1 s | BOSS01_ASYMMETRIC_FRONTIER_PASS X1_4regime_lower_switch_u*=-1/15_symbolic=EXACT X2_7regime_upper_rLob_43/154_-47/146_Gau |
| paper-named verifier verification/verify_frontier_complete_regimes.py | PASS | 1.5 s | FRONTIER_REGIMES_PASS claims=73 cells=2400 L_regimes=4 U_regimes=7 families=6 tightness=exact pointwise=factor_reduction |
| tectonic main.tex | PASS |  | 0 warnings, 7 pages |
