# Run Record — Version 1.0.2 (post-release review)

Clean-room verification of the Version 1.0.2 archive after fresh extraction into an empty directory.

| Check | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 7/7 files OK, 0 unmanifested |
| `python3 -I -S -B -W error verification/verify_delsarte_barrier.py` | PASS | Exit 0, empty stderr, `ALL DELSARTE BARRIER CHECKS PASS (0 FAIL)` |
| `python3 -O -I -S -B -W error verification/verify_delsarte_barrier.py` | PASS | Exit 0, empty stderr, byte-identical stdout (`0` diff) |
| `python3 -I -S -B -W error verification/verify_delsarte_barrier.py --negative` | PASS | Exit 2, `NEGATIVE_CONTROL_REJECTED: n=14 floor(4n/7)=8 > floor((3n-3)/5)=7` |
| `pdflatex` 3-pass build | PASS | 9 pp. A4, 0 errors, 0 warnings, 0 overfull/underfull boxes |

## Exact PDF Build Record

- File: `paper/Jung_2026_linear-fixed-point-delsarte-barrier-1.0.2.pdf`
- Tool: `pdflatex` (`pdfTeX-1.40.24`), 3 passes
- CreationDate: `Thu Dec 24 17:54:10 2026 UTC`
- Pages: 9 (A4, `595.276 x 841.89 pts`)
- Size: `506,709` bytes
- SHA-256: `21a2a5b71f9f5a6f11cf625fee1202bccf0399d0b598e05e6f8dd1811f0e575c`
- Concept DOI: https://doi.org/10.5281/zenodo.25314321
- Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25548693

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25616810
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
