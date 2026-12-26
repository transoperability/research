# Verification Run Record

- Manuscript: *Weighted Cartesian Products and Hypercubes in Graph Burning: Hamming-Volume Thresholds and Anisotropic Dimension Freezing* (`1.0.0`)
- Script: `verification/verify.py` (imports: `heapq`, `sys`; pure integer arithmetic)
- Dual-mode commands:
  - `python3 -I -B verification/verify.py` -> exit code `0`
  - `python3 -I -B -O verification/verify.py` -> exit code `0`
  - Output diff: empty (identical stdout)
- Stdout SHA-256: `2c06f9bbfa593513d115bd4fe3b39a1b2d26b29a6b109acb92529a8d8b508786`
- Summary: `CHECKS=497`, `FAILURES=0`, `MPR_STRICT_IMPROVEMENTS=4`
- Recomputed rows: `Q_2(1..8)=2,3,4,4,4,4,4,4`; `Q_3(1..8)=3,4,5,5,6,7,8,8`; `Q_4(1..6)=3,5,6,7,8,8`; `Q_3(1,1,1..8)=3,3,3,3,3,3,3,3`
- Negative/error probes:
  - `--negative` -> exit code `1` (`FAILURES=1`)
  - `--bogus` -> exit code `2`
- Build: 3-pass `pdflatex` -> `paper/main.pdf` (3 pages, 0 errors, 0 warnings, 0 overfull boxes, 0 undefined references)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25649894
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
