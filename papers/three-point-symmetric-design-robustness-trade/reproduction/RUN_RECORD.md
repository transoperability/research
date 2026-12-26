# Build and Verification Record

## Deposited PDF
- File: multilayer_slab_heat_design_v1.0.0.pdf
- Pages: 6 (A4, 595.276 x 841.89 pts)
- Bytes: 261915
- SHA-256: fa9225e75dce3d032f7c16134e1a21569c08e294c88ac1979768a43194a5e8e1
- Producer: pdfTeX-1.40.24
- CreationDate: Thu Dec 24 15:33:53 2026 UTC
- LaTeX log: CLEAN_LOG (0 warnings, 0 overfull/underfull hboxes across 3 passes)

## Python Exact-Rational Verification (Local)
- `heat_slab_design_checks.py`: 16/16 PASS in both `python3 -I -B` and `python3 -I -B -O` (identical stdout, empty stderr, exit 0); `--mutate 1..4, 99` exit 1.
- `heat_slab_design_replay.py`: 8/8 PASS in both `python3 -I -B` and `python3 -I -B -O` (identical stdout, empty stderr, exit 0); `--negative` and `--mutate 1..4` exit 1.
- `check_independent_heat_slab_design.py`: A-F ALL PASS in both `python3 -I -B` and `python3 -I -B -O` (identical stdout, empty stderr, exit 0); `--mutate 1..4` exit 1.

## Archival Lean 4 File
- `HeatSlabDesign.lean` (Lean 4.35.0 core, 8 theorems) included unmodified; not re-compiled locally because `lean` is not installed in the build environment.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25621243
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
