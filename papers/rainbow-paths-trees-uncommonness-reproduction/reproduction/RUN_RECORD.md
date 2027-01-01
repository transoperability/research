# Build and Verification Record (Version 1.0.0)

- TeX engine: pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)
- Python runtime: Python 3.11.2
- Build environment: `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`
- LaTeX passes: 3 passes, repeated twice from a clean directory (byte-identical PDF output confirmed)
- Log cleanliness: `CLEAN_LOG_HITS=0` (zero Overfull/Underfull/Warning/Undefined/Missing/Error lines)
- PDF page count: 11 pages (A4)
- Verifier checks:
  - `python3 -I -B -W error verify_rainbow_paths_trees.py` -> exit 0, `RAINBOW_PATHS_TREES_VERIFICATION_PASS`
  - `python3 -I -B -O -W error verify_rainbow_paths_trees.py` -> exit 0, stdout byte-identical to standard mode
  - `--negative 1..4` -> all exit 1 (fail-closed)
  - `--bogus` -> exit 2 (fail-closed)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25878933
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file rainbow-paths-trees-uncommonness_1.0.0.pdf was typeset again with its DOI: 179613 bytes, SHA-256 e69fad7e41eb3d036507f7a1a77a0dc409e5e069901b12c3d5b2c6f8fb4d91cd. SHA256SUMS lists the deposited bytes.
