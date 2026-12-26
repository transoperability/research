# RUN_RECORD — Pipelined Ball-and-Path Cover Absorption (v1.0.0)

- **Date:** 2026-12-16
- **Verifier:** `verification/verify.py` (`python3 -I -B` and `python3 -I -B -O`)
- **Checks:** `14/14` passed, `AST=(0, 0, 0, 0, 0, 0, 0)`, `DIFF=0`
- **Witnesses:**
  - `W1`: `bw=4, pipe=5, hyb=7, tree=9, fix=11`
  - `W2`: `bw=4, pipe=4, hyb=6, tree=8, fix=9` (exact tightness)
  - `W3`: `bw=3, pipe=5, hyb=6, tree=7, fix=8`
- **Build & Parity:** 3-pass `pdflatex`, 2 balanced pages, `OVERFULL=0`, `ZERO_LEAK_HITS=0`, clean-room replay `REPLAY_DIFF=0`, `PDF_PARITY_OK=True`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25625635
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
