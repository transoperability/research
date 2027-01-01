# Maximum lengths of nonbinary linear half-Singleton insdel codes

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY / ORCID 0009-0007-6512-3326 / https://www.transoperability.com
Date: January 1, 2027
Version: 1.0.2
Concept DOI: `10.5281/zenodo.25835415`
Previous public versions: `10.5281/zenodo.25842735` (1.0.1), `10.5281/zenodo.25835416` (1.0.0)
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT; insdel codes; half-Singleton bound; Reed-Solomon codes; coding theory
License: CC-BY-4.0

## Contents
- `nonbinary-half-singleton-lengths-1.0.2.pdf`: Manuscript (A4, 4 pages, 458995 bytes, SHA-256 `64a0d6bae27858692f70785ae045139bd3bd29edf79e258d950278360828a27e`).
- `nonbinary-half-singleton-lengths-1.0.2.tex`: LaTeX source (20115 bytes, SHA-256 `9fc9350c56398ecd7f602e7686fcb6e7d6c2eae85336835eaab9d6e4b3514fb7`).
- `verify_nonbinary_half_singleton.py`: Standalone exact-integer and symbolic Z[a] verifier (uses only `sys`, 21354 bytes, SHA-256 `b6a5b4f70c8def4df2e315191eafad5ccfa807aa58c80f439ff53159d046e50b`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
Run from the top directory of the extracted archive:
```
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verify_nonbinary_half_singleton.py
python3 -I -S -B -O -W error verify_nonbinary_half_singleton.py
```
Both commands exit 0 with identical stdout (1320 bytes, `NONBINARY_HALF_SINGLETON_ALL_PASS`) and empty stderr. Negative controls `--negative 1..4` each exit 1; invalid flags (`--negative 0`, `--negative 5`, `--bogus`) exit 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865402
