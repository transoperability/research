# The C4-Petal Obstruction and Counterexamples for Sparse-Hub Average Equal Treatment (v1.0.3)

Version: 1.0.3 (January 1, 2027)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
License: CC-BY-4.0
Concept DOI: 10.5281/zenodo.25469050 (prior versions: v1.0.2 `10.5281/zenodo.25828465`, v1.0.1 `10.5281/zenodo.25469051`)

## Contents
- `main.pdf` — 6-page A4 manuscript (SHA-256: `970417c8b58fc4cdc7569391ce06f0c9321fdd3a80f7ed764138b1d8f0c70db0`)
- `main.tex` — LaTeX source (SHA-256: `19d2a18dc2208b0aa41b857938ad840c7b78f8c6c0e0bed5091f7dea7d9da4ca`)
- `verify_sparse_hub_avg_eq.py` — exact rational verifier (SHA-256: `db945337fe28708d3d7b817725b5724309ae16fe8c8ba7dae050a0ac07248143`)
- `run_IB.txt`, `run_IO.txt` — deterministic replay logs
- `RUN_RECORD.txt` — dual-mode verification, negative control, and CLI exit record
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — summary of changes in v1.0.3
- `SHA256SUMS` — SHA-256 checksums for all files

## Reproducing the Verification

From this folder:

```bash
python3 -I -S -B verify_sparse_hub_avg_eq.py > run_IB.txt
python3 -I -B -O verify_sparse_hub_avg_eq.py > run_IO.txt
diff -u run_IB.txt run_IO.txt
sha256sum -c SHA256SUMS
```

Expected stdout SHA-256: `5c4fcc6c7a26b623456574a4b1e8c90500acfa61ab4dba1632979bd2e860bdfb`.

Negative controls (`--negative 1` through `--negative 4`) exit with status `1`; invalid arguments (`--bogus`) exit with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25850604
