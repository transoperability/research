# Biregular Counterexamples, One-Odd-Cycle Classification, and Exact Dumbbell Maximum Linear Arrangement

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
- **Version:** 1.0.1
- **License:** CC-BY-4.0

## Contents

- `maxla-bipartite-bicyclic-bounds_1.0.1.pdf` — compiled A4 manuscript (10 pages)
- `main.tex` — LaTeX source (with embedded TikZ Figure 1)
- `verify_maxla_bipartite_bicyclic.py` — standalone pure-integer Python verifier (`sys` only)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — version history
- `RUN_RECORD.md` — deterministic build and verification log
- `SHA256SUMS` — SHA-256 checksums for all 7 non-manifest files

## Quick Replay

Run all checks from the extracted top folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verify_maxla_bipartite_bicyclic.py
python3 -I -S -B -O -W error verify_maxla_bipartite_bicyclic.py
```

Negative controls (`--negative 1` through `--negative 5`) fail closed with exit code `1`; invalid CLI flags exit with code `2`.

## Build Parity

- **Compiler:** `pdflatex` (3-pass deterministic build, `TZ=UTC`, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`)
- **PDF:** `maxla-bipartite-bicyclic-bounds_1.0.1.pdf` (10 pages, A4, `150054` bytes, SHA-256 `d091780be3703b8508575ac486886f56c421812d040a36847516253585fc1881`)
- **LaTeX Source:** `main.tex` (SHA-256 `caf5036a6761be423e6445f53ac2d9abdc5fc989993f7dcde09f0e53d63ba349`)
- **Verifier:** `verify_maxla_bipartite_bicyclic.py` (SHA-256 `aef7ea4f250a172a25917709acb0f68e382d715d0ed5f25b94a2a9c34a017844`)

Concept DOI for all versions: https://doi.org/10.5281/zenodo.25857426

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858892
