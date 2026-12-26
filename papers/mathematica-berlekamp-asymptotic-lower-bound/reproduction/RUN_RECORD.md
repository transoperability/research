# Run record — version 1.0.4, 24 December 2026

Previous version: `10.5281/zenodo.25546749` (1.0.3). Concept DOI: `10.5281/zenodo.24748766`.

## 1.0.4 Post-Release Review Verification (2026-12-24)

| Step | Result | Output / Details |
| --- | --- | --- |
| `python3 -I -B verification/verify_berlekamp_lb_20261202.py` | PASS (`rc=0`, `stderr=0B`) | `BERLEKAMP_LB_PASS checks=7 fails=0 bs71_hi=0.7978845608 psi_opt_lo=0.8036158526 gain_lo=+0.0057312918 c_eff_hi=49.6778 positive_controls=3 negative_controls=4` |
| `python3 -I -B -O verification/verify_berlekamp_lb_20261202.py` | PASS (`rc=0`, `stderr=0B`, `diff=0`) | Byte-identical stdout vs. `-I -B` |
| `python3 -I -B verification/verify_berlekamp_lb_20261202.py --negative` | PASS (`rc=2`) | Unknown CLI arguments rejected with usage message |
| `python3 -I -B verification/verify_berlekamp_finite_asymptotic_v2.py` | PASS (`rc=0`, `stderr=0B`) | `BERLEKAMP_V2_PASS checks=17 fails=0 c_hi=49.67780 err3_hi=4.9909 err4_hi=32.6870 n_cross=76125625` |
| `python3 -I -B -O verification/verify_berlekamp_finite_asymptotic_v2.py` | PASS (`rc=0`, `stderr=0B`, `diff=0`) | Byte-identical stdout vs. `-I -B` |
| `python3 -I -B verification/verify_berlekamp_finite_asymptotic_v2.py --negative` | PASS (`rc=2`) | Unknown CLI arguments rejected with usage message |
| `pdflatex main.tex` (3 passes) | PASS (`rc=0`) | 0 errors, 0 warnings, 0 overfull boxes, 6 pages, 411586 bytes |

Verifier and artifact SHA-256:
- `verification/verify_berlekamp_lb_20261202.py`: `215249e2e814b1ced4317744e081432c2ac95963932ee6880b2b2766556e5005`
- `verification/verify_berlekamp_finite_asymptotic_v2.py`: `8407480517239b512c9664457efce0a0b8d8263748e459e8b5df0609d5752609`
- `paper/main.tex`: `5b73330b27347b3e1faec9893f217e4994d9755c72529840d64cc4d9699339d7`
- `paper/main.pdf`: `ac601a3aebe20a6f05a9da1397b99483dea9a4bfbf4f02d76a005cb3029560f7`

Note: Lean 4 (`certificates/BerlekampAsymptoticLower.lean`) is unchanged from 1.0.2/1.0.3 and was not recompiled in this environment (no `lean` binary installed).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25601734
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
