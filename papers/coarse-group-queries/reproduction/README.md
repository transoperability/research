# Coarse Properties of Finite Groups from Random Multiplication-Table Queries

Version: 1.0.0 (December 25, 2026)
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)

## Contents
- `paper/main.tex` — LaTeX source for the manuscript.
- `coarse-group-queries-1.0.0.pdf` — Compiled PDF (matches the standalone PDF byte-for-byte).
- `verification/check_independent_coarse_group_queries.py` — Sole Python reproduction entry point (pure stdlib; invalid arguments exit 2; `--mutate 1..4` exit 1).
- `verification/CoarseGroupQueries.lean` — Lean 4 arithmetic-only formalization (`thm03` covers only the multi-component embedding budget; no group theory formalized). Note: `lean` was not installed on the build VM, so Lean replay was not re-executed during packaging.
- `SHA256SUMS` — SHA-256 checksums for all other files in this archive.

## Reproduction
```sh
python3 -I -S -B -W error verification/check_independent_coarse_group_queries.py
```
Expected result: `RESULT ALL PASS`, exit code `0`.

## Reference
Addresses Problem 25 (§6, PDF p. 23) of P. Balister, F. Illingworth, A. Scott, and Y. Tamitegama, "Reconstructing Groups", arXiv:2612.23357v1.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628679
