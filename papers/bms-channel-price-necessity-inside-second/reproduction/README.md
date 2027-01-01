# A second-order Abel cone criterion for BMS channel price necessity

*Sequence-level witnesses; channel realization and price bridge open*

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)  
**Version:** `1.0.3` (January 1, 2027)  
**Prior public versions:** `1.0.2` DOI `10.5281/zenodo.25855283` · `1.0.1` DOI `10.5281/zenodo.25834900` · `1.0.0` DOI `10.5281/zenodo.25828188` · concept DOI `10.5281/zenodo.25828187`  
**Primary reference:** Shrinivas Kudekar and Rüdiger Urbanke, *Degree Scaling Near Capacity for Uncoupled LDPC Ensembles under Belief Propagation*, `arXiv:2612.39978v1 [cs.IT]` (December 23, 2026).

## Contents

- `paper.pdf` — Typeset A4 manuscript (exact page count checked with `pdfinfo`).
- `paper.tex` — Complete LaTeX source.
- `verify_bms_price_cone_gap_combining.py` — Pure-integer Python 3 verifier checking finite rational grids and unweighted sequence-level witnesses (runs with no arguments; `--negative 1..4` exit `1`; invalid arguments fail closed with exit `2`; does not prove general channel necessity or bridge entropy separation to channel price).
- `verify_bms_price_cone_gap_combining.c` — Companion C99 verifier (v1.0.0 archival header; invalid `--negative` flags fail closed with exit `2`).
- `verify_bms_price_cone_gap_combining.lean` — Companion Lean 4 formalization (v1.0.0 archival headers/names; not re-compiled in this release).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce

```sh
python3 -I -B verify_bms_price_cone_gap_combining.py
python3 -I -B -O verify_bms_price_cone_gap_combining.py
```

Both commands exit `0` with empty stderr and emit identical stdout ending in `ALL_PASS_BMS_PRICE_CONE`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858462

## Final deposited PDF

The deposited file paper.pdf was typeset again with its version DOI on page 1: 118121 bytes, SHA-256 796d92f46b2ea585ee520bff420c85bc4b784fb26e37b70fc60db901ad816db7. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
