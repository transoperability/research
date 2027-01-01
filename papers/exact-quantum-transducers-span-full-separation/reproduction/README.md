# Bias shifts, an orthogonal witness and gauge chord identities motivated by exact quantum transducers

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.3` (January 1, 2027)  
**Prior public versions:** `1.0.2` (`10.5281/zenodo.25849925`), `1.0.1` (`10.5281/zenodo.25832334`); Concept DOI `10.5281/zenodo.25828329`.  
**Primary references:** de Hart and Jeffery, `arXiv:2612.45088v1 [quant-ph]` (December 28, 2026); Belovs, Jeffery, and Yolcu, *Quantum* 8, 1444 (2024), `doi:10.22331/q-2024-08-23-1444`; Belovs and Jeffery, `arXiv:2502.09249` / *Quantum* 10, 2039 (2026); Dubus and Roland, `arXiv:2610.02133 [quant-ph]` (2026).

## Contents

- `paper.pdf` — Typeset A4 manuscript (exact page count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source.
- `verify_dehart_jeffery_transducer_purification.py` — Pure-integer Python 3 verifier (runs with no arguments from the top-level folder).
- `verify_dehart_jeffery_transducer_purification.c` — Companion strict ISO C99 verifier.
- `verify_dehart_jeffery_transducer_purification.lean` — Companion Lean 4 formalization (not executed on this packaging host; no local Lean toolchain installed).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
python3 -I -B verify_dehart_jeffery_transducer_purification.py
python3 -I -B -O verify_dehart_jeffery_transducer_purification.py
```

Both commands exit `0` with zero stderr and emit identical stdout ending in:

```
ALL_6_BLOCKS_PASS DEHART_JEFFERY_2612_45088_EXACT_TRANSDUCER_PURIFICATION
```

Negative controls `--negative 1` through `--negative 4` exit `1`; invalid arguments exit `2`.

Companion C99 build and check:

```sh
gcc -std=c99 -O2 -Wall -Wextra -Werror verify_dehart_jeffery_transducer_purification.c -o verify_c99
./verify_c99
```

Emits bit-identical stdout to the Python verifier (exit `0`, zero stderr).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25860106

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 130639 bytes, SHA-256 d4df63bc9ed725852beead3ef1966ec6a8f9186d445186de16e1f0d9240c4147. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
