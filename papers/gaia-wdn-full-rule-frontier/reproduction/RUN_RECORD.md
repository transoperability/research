# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `gaia-wdn-full-rule-frontier-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/WdnFullRuleSoundness.lean | PASS | 5.9 s | 'WdnFullRuleSoundness.ewc_b_implies_star' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C1 verification/verify_wdn_full.py | PASS | 0.2 s | GAIA WDN FULL-RULE VERIFIED (-O IMMUNE): stars=2,3 hanoi=5(red2_k4=0) anytown_b=22 anytown_e=24 net3=38 dtown=131 ltown= |
| C2 verification/WdnFullRuleSoundness.lean | PASS | 6.2 s | 'WdnFullRuleSoundness.ewc_b_implies_star' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_wdn_full.py | PASS | 0.2 s | GAIA WDN FULL-RULE VERIFIED (-O IMMUNE): stars=2,3 hanoi=5(red2_k4=0) anytown_b=22 anytown_e=24 net3=38 dtown=131 ltown= |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
