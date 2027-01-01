# Disproof of the Liang-Wu Conjecture and a Cyclomatic Criterion for Path Isolation (v1.0.6)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)

## Contents
- `pk-isolation-cyclomatic-criterion_1.0.6.pdf`: Compiled A4 manuscript (`9 pp.`).
- `main.tex`: LaTeX manuscript source.
- `verify_pk_isolation_sharp_bounds.py`: Portable pure-integer standard-library verifier (`sys` only, zero floats, zero assertions, zero true divisions).
- `CITATION.cff`: Machine-readable citation metadata (Concept DOI `10.5281/zenodo.25852871`, prior releases `v1.0.0` through `v1.0.5` under `identifiers`).
- `CHANGELOG.md`: Summary of changes from `v1.0.0` through `v1.0.6`.
- `RUN_RECORD.md`: Deterministic candidate build and verification record.
- `SHA256SUMS`: SHA-256 manifest for all 7 non-manifest files.

## Build Parity
- Manuscript PDF: `pk-isolation-cyclomatic-criterion_1.0.6.pdf` (`421363` bytes, `9 pp.` A4, SHA-256 `57478a131a16cfce75e3a48d354357ed1eeabf9faf742de99af003a3dc29d298`)
- LaTeX source: `main.tex` (SHA-256 `311f947237c0a4a54436f9e6bb218eb891db89055ec9b76d228f6dfa5ab2d4b3`)
- Verifier script: `verify_pk_isolation_sharp_bounds.py` (SHA-256 `d43bb66bcb98ac74b389d3da70b6dfb53e1274c4a318b16d91bc06ae5cfc3d6e`)

## Verification
Run from the extracted top folder:
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verify_pk_isolation_sharp_bounds.py
python3 -I -S -B -O -W error verify_pk_isolation_sharp_bounds.py
```
Both Python runs exit `0` with empty stderr and identical stdout (`440` bytes, SHA-256 `9c2580c1359bf8cf1ae51a4bc907fb18d8f52959a06c5c4277718866a7e69bad`).
Note on `CHECK1_CYCLOMATIC_DISPROOF`: the token `k26_m3000_arith_smin=201` reports the pure-integer inequality check at $m = 3000$ ($201 > 200$); it is an arithmetic test value rather than a realizable girth-$\ge 27$ cubic graph (the Moore bound requires $m \ge 36861$, as noted in Section 6).
Adversarial negative controls (`--negative 1` through `--negative 4`) exit `1`, and invalid CLI flags (`--bogus`, `--negative 5`, `--negative abc`, `--negative`) exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25875917
