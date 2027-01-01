# Run Record — Version 1.0.2

**Date:** January 1, 2027  
**Script:** `verification/verify_clique_threshold.py`  
**Script SHA-256:** `b0ed8d99f70658b6c481398b5519da830e241087b4fd36fcf0fe173e83d8382d`

## Dual-Mode Execution

```text
Command 1: python3 verification/verify_clique_threshold.py
Exit code: 0

Command 2: python3 -O verification/verify_clique_threshold.py
Exit code: 0

Stdout diff bytes: 0
Stdout SHA-256: 302567157f51ba3459e1e292223b9696c9b02015c8fd231b03e8f07b32a4650a
Stdout:
PASS 84/84: venn=(99,26,m4=6,m5=5) witnesses=80 controls=80 anchor_3_3=(V=35,E_union=102,E_full=117,cuts=[5, 5, 5]) anchor_4_1=(V=18,E_union=17,E_full=23,cuts=[1, 2, 2, 2]) corollary_pairs=55
```

## Notes

- No changes were made to `verification/verify_clique_threshold.py` or `paper/fig_clique_threshold.pdf` between Version 1.0.1 and Version 1.0.2.
- All numerical claims reported in `paper/main.tex` match the script output above.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25858359
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 111876 bytes, SHA-256 54d8fd185fe77c890a35c2b3eef16a85c3fdee6e31ca17b8a71f8f43b6294485. SHA256SUMS lists the deposited bytes.
