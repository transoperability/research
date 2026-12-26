# Run record — version 1.0.0, 15 December 2026

Reproduction archive: `lipscomb-boranes-1.0.0.zip`.

| Step | Result | Notes | Last line |
| --- | --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | All bundle files verified | OK |
| python3 -I -B verification/verify.py | PASS | Exact rational AST (floats=0, asserts=0, aug_div=0, execs=0) | ALL 9 GATES PASSED: LIPSCOMB BORANES STYX WADE-MINGOS DELTAHEDRA AND 3C-2E HUCKEL VERIFIED |
| python3 -I -B -O verification/verify.py | PASS | 0-byte diff vs non-O | ALL 9 GATES PASSED: LIPSCOMB BORANES STYX WADE-MINGOS DELTAHEDRA AND 3C-2E HUCKEL VERIFIED |

Release PDF built from paper/main.tex using Tectonic.
