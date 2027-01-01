# Linear Rainbow Uncommonness and Exponential Amplification for Paths and Degree-2-Rich Trees (Version 1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, www.transoperability.com)

## Contents of the extracted top folder

- `rainbow-paths-trees-uncommonness_1.0.0.pdf`: Compiled 11-page A4 manuscript.
- `main.tex`: Complete LaTeX source.
- `fig_rainbow_frontier.pdf`: Vector figure (2 panels) embedded in `main.tex`.
- `verify_rainbow_paths_trees.py`: Exact arbitrary-precision integer verifier (standard library only, zero floating-point operations, zero assertions, fail-closed CLI).
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.md`: Compiler versions, deterministic build environment, and verification log.
- `SHA256SUMS`: SHA-256 digests for all files in the extracted top folder.

## Verification

From the extracted top folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -B -W error verify_rainbow_paths_trees.py
python3 -I -B -O -W error verify_rainbow_paths_trees.py
python3 -I -B -W error verify_rainbow_paths_trees.py --negative 1
python3 -I -B -W error verify_rainbow_paths_trees.py --negative 2
python3 -I -B -W error verify_rainbow_paths_trees.py --negative 3
python3 -I -B -W error verify_rainbow_paths_trees.py --negative 4
```

All four `--negative` modes must exit with status `1`, and unrecognized flags exit with status `2`.

## Deterministic PDF rebuild

```bash
SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
```
Run three passes from a clean directory to reproduce `rainbow-paths-trees-uncommonness_1.0.0.pdf`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25878933
