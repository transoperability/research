# Build and Verification Run Record

## Deterministic PDF Build

- Tool: `pdflatex` (3-pass deterministic compilation with `TZ=UTC`, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`)
- Two independent builds verified bit-identical:
  - Output: `maxla-bipartite-bicyclic-bounds_1.0.1.pdf`
  - Pages: `10` (A4)
  - Size: `488090` bytes
  - SHA-256: `d091780be3703b8508575ac486886f56c421812d040a36847516253585fc1881`
  - Warnings / overfull hboxes / undefined references: `0`

## Pure-Integer Verifier Replay

- Script: `verify_maxla_bipartite_bicyclic.py` (SHA-256 `aef7ea4f250a172a25917709acb0f68e382d715d0ed5f25b94a2a9c34a017844`)
- AST audit: `imports=['sys']`, `floats=0`, `asserts=0`, `truedivs=0`
- Dual-mode replay (`python3 -I -S -B -W error` and `python3 -I -S -B -O -W error`):
  - Exit status: `0`
  - Empty stderr, byte-identical stdout (`392` bytes, SHA-256 `2b0429ea3056ab927af241f6024ca275494b40845cee8ce126680fb45168b5e5`)
  - Final line: `ALL_CHECKS_PASSED_MAXLA_BIPARTITE_BICYCLIC`
- Negative controls (`--negative 1..5`): exit status `1` (5/5 rejected)
- Invalid CLI flag (`--bogus`): exit status `2`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25858892
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file maxla-bipartite-bicyclic-bounds_1.0.1.pdf was typeset again with its DOI: 150054 bytes, SHA-256 d091780be3703b8508575ac486886f56c421812d040a36847516253585fc1881. SHA256SUMS lists the deposited bytes.
