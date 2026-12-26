# Run record — version 1.0.3, 15 December 2026

Fresh replay of `appt-m4-exact-and-threshold-1.0.3`:

| Step | Result | Notes |
| --- | --- | --- |
| `proof_files/ApptM4ExactTheory.lean` | PRESERVED (1.0.2) | Byte-for-byte unchanged from `1.0.2`; Lean 4.35.0 not installed in this container |
| `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B verification/verify_appt_m4_exact.py` | PASS | Pure-integer mode; `APPT_M4_EXACT_AND_THRESHOLD_VERIFIED` |
| `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_appt_m4_exact.py` | PASS | 0-byte `diff` against non-`-O` run |
| `pdflatex main.tex` (x2) | PASS | 11 pages, 0 errors, 0 overfull boxes |
| `sha256sum -c SHA256SUMS` | PASS | 9/9 OK |

## Release verification, 15 December 2026
The archived Lean source was checked with Lean 4.35.0. Both Python replay modes gave identical output. The checksum manifest covers all files except itself.
