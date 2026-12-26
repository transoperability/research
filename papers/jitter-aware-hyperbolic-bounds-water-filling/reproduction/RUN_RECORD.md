# Build and Verification Record

## Deposited PDF
- File: jitter_hyperbolic_rms_v1.0.0.pdf
- Pages: 6 (A4, 595.276 x 841.89 pts)
- Bytes: 322628
- SHA-256: c8ef03befaf1f49547b057fe864dc98e0260b05fa66f5d5ed2f7cac634bf4219
- Producer: pdfTeX-1.40.24
- CreationDate: Thu Dec 24 15:48:34 2026 UTC
- LaTeX log: CLEAN_LOG (0 warnings, 0 overfull/underfull hboxes across 3 passes)

## Local Verification Results
- Python verifier (`python3 -I -B` vs `python3 -I -B -O`): identical stdout, empty stderr, exit 0, `SUMMARY A=6 A_DOM=6 B=2 C=7 D=6`, `TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`; `--negative` exits 1.
- ISO C99 verifier (`gcc -O2 -Wall -Wextra`): 0 warnings, empty stderr, exit 0, bit-identical `TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`; `--negative` exits 1.
- Independent RTA check (`python3 -I -B rta.py`): 29,413 passing random task sets (4,415 with product > 1.9), 0 exact-RTA failures.

## Archival Lean 4 File
- `DeppertJansenLoosePirottonSchiller261235888JitterHyperbolic.lean` (Lean 4.35.0 core, 12 theorems) included unmodified; not re-compiled locally because `lean` is not installed in the build environment.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25615817
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
