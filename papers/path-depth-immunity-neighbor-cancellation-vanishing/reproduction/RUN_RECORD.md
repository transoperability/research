# Run Record

Manuscript: Path-Depth Immunity and Neighbor-Cancellation Vanishing in Average-Degree-Equalized Coalition Games
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
Website: https://www.transoperability.com
Version: 1.0.1
Concept DOI: 10.5281/zenodo.25466318
Date: 2027-01-01
License: CC-BY-4.0

## Build & PDF Metadata

- TeX engine: `pdfTeX` (`LaTeX with hyperref`, 2 passes, zero errors, zero warnings, zero overfull boxes)
- Page count: `4 pp.`
- Page size: `595.276 x 841.89 pts` (A4)
- PDF file: `main.pdf` (`98763` bytes, SHA-256 `1c74630399bc898be2cb0d49b9350ebf1eedd54e5b2b1d641e5f954efdf7029c`)
- TeX source: `main.tex` (SHA-256 `7c102c4167f8f43e6b1b056d9a3cfced276bb60b17b324dd995e4b9bcb783ddd`)

## Verifier Execution (Dual-Mode)

- Script: `verify_path_depth_avg_eq.py` (`11745` bytes, SHA-256 `e42d6c87a5568957569f182b88cd407a4c98b845369a67bd3e5b929e5fd14d21`)
- Mode 1: `python3 -I -S -B verify_path_depth_avg_eq.py` -> exit `0`
- Mode 2: `python3 -I -B -O verify_path_depth_avg_eq.py` -> exit `0`
- Stdout diff: byte-identical (`DIFF=0`)
- Stdout SHA-256: `341697a6052a9a8f392339cfa3a883711e10fc39d11c11a8aea3f70ded66f647`
- Counters: `THEOREM1_CHECKS=69`, `THEOREM2_AND_SC_CHECKS=16`, `BREADTH_CHECKS=19`, `TOTAL_CHECKS=104`, `STATUS=PASS_ALL`
- Negative controls: `--negative 1..2` -> exit `1`; `--bogus` and `--negative 9` -> exit `2`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25852584
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file main.pdf was typeset again with its DOI: 98763 bytes, SHA-256 1c74630399bc898be2cb0d49b9350ebf1eedd54e5b2b1d641e5f954efdf7029c. SHA256SUMS lists the deposited bytes.
