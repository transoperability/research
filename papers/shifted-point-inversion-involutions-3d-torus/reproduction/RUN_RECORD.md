# Run Record — v1.0.2

Date: 2026-12-22
Command (normal): `python3 -I -B evidence/verify.py`
Command (optimized): `python3 -I -B -O evidence/verify.py`
Dual-mode diff: 0 bytes

## Verifier Output
```
AST_SELF_AUDIT=PASS VIOLATIONS=0
WITNESS_SHA16=5572b9ad26383722
ALL_MODES_SHA16=0cbba3129c0f7848
OTHER_SHIFTS_SHA16=cc46cc8c5764a84b
POS_CONTROL_1=PASS D3_RANKS=(35, 35, 35, 35)
POS_CONTROL_2_3=PASS SIGMA_I_TOTAL=8 SIGMA_J_TOTAL=14
SIGMA_I_COUNTS=[1, 3, 1, 3]
SIGMA_J_COUNTS=[3, 4, 4, 3]
ALL_MODES_EXACT=PASS CHECKED=382 EXACT_I=[1, 3, 1, 3] EXACT_J=[3, 4, 4, 3]
OTHER_SHIFTS_LOWER=PASS COUNTS=[4, 5, 5, 4] TOTAL=18
NEG_CONTROL_1=PASS
NEG_CONTROL_2=PASS
NEG_CONTROL_3=PASS
SHARPNESS_1=PASS
SHARPNESS_2=PASS
OVERALL=PASS
```

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25639970
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
