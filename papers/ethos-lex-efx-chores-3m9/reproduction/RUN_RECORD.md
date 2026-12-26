# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `ethos-lex-efx-chores-3m9-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/EfxChoresSoundness.lean | PASS | 1.9 s | 'farkas_dot_contradiction' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_efx_chores.py | PASS | 11.4 s | EFX CHORES 3M VERIFIED (-O IMMUNE): m7_regimes=63/63 m7_farkas_duals=117340 m8_m9_regimes=3/3 m8_m9_duals=13453 drat=66/ |
| C2 verification/EfxChoresSoundness.lean | PASS | 0.3 s | 'farkas_dot_contradiction' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_efx_chores.py | PASS | 11.2 s | EFX CHORES 3M VERIFIED (-O IMMUNE): m7_regimes=63/63 m7_farkas_duals=117340 m8_m9_regimes=3/3 m8_m9_duals=13453 drat=66/ |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
