# Verification Run Record

- Manuscript: *Weighted Lexicographic Products in Graph Burning: W-Scaled Clique Equivalence, Neighbor-Relay Saturation, and Module Divergence* (`1.0.0`)
- Script: `verification/verify.py` (imports: `heapq`, `sys`; pure integer arithmetic)
- Dual-mode commands:
  - `python3 -I -B verification/verify.py` -> exit code `0`
  - `python3 -I -B -O verification/verify.py` -> exit code `0`
  - Output diff: empty (identical stdout)
- Stdout SHA-256: `b9a64d44c01fa28b9ee708e64512a66cfa5c0b1f514b8ae0f79c1ded24eb1b4e`
- Summary: `CHECKS=149`, `FAILURES=0`
- Negative/error probes:
  - `--negative` -> exit code `1` (`FAIL IND_RELAY_BOUND P_3(1) 3 4 4 3`, `FAILURES=1`)
  - `--bogus` -> exit code `2`
- Build: 3-pass `pdflatex` -> `paper/main.pdf` (3 pages, A4, 0 errors, 0 warnings, 0 overfull boxes, 0 undefined references)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25649843
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
