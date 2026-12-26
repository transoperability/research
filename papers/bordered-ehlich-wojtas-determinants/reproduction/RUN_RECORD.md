# Run record — version 1.0.3, 23 December 2026

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 11/11 OK |
| python3 -I -S -B -O -W error verification/verify_hadamard_1step_amp_0579_20261206.py | PASS | `HADAMARD_1STEP_AMP_0579_ALL_PASS (8/8 Bareiss witnesses, 3/3 cleared bounds, 3/3 counterexamples)` |
| python3 -I -S -B -O -W error verification/verify_hadamard_0579_moments.py | PASS | `HADAMARD_0579_MOMENTS_ALL_PASS (8/8 structure, 3/3 anchors, 3/3 enumeration, 7 constants, fixed point, 4/4 counterexamples)` |
| python3 -I -S -B -W error / -O verification/verify_exact_ehlich_and_fixedpoint_v1.py | PASS | `EXACT_EHLICH_FP_PASS checks=29 fails=0 witnesses=8 positive_controls=2 negative_controls=3` (diff=0) |
| pdflatex 3-pass deterministic build | PASS | 0 errors |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25623300
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
