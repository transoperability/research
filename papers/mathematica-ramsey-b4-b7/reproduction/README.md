# Sixteen neighborhood cases for the book Ramsey number R(B4,B7)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · www.transoperability.com

Version: `1.0.9` (January 1, 2027; first published December 1, 2026)

Concept DOI (all versions): `10.5281/zenodo.24706790` (prior version 1.0.8: `10.5281/zenodo.25842537`)

## Contents

- `paper/main.pdf` — manuscript PDF (12 pages, A4).
- `paper/main.tex` — LaTeX source.
- `certificates/ramsey_b4_b7_proof.md` — summary of the Goodman–Pigeonhole identity and archive replay scope.
- `verification/mapping_ramsey_b4_b7_v1.md` — frontier mapping and December 2026 literature note.
- `verification/verify_ramsey_b4_b7_v1.py` — pure-Python verifier (default, no arguments; optional `--sat` prints the 22 DIMACS formulas).
- `verification/SAT_REPLAY.md` — optional SAT/DRAT replay of those 22 formulas: a short shell script to copy out and run (needs `kissat` and `drat-trim` on `PATH`).
- `verification/verify_ramsey_104.py` — pure-integer verifier for one-vertex extension exclusion and five `Delta_R = 9` degree distributions.
- `verification/verify_ramsey_105.py` — pure-integer verifier for the `2,541` admissible degree distributions and `k_min = 6 / 11` bounds.
- `verification/verify_ramsey_106.py` — pure-integer verifier for the seven extremal blue neighborhoods and `k <= 4` repair impossibility on `C_BEST_ERR2_n22`.
- `witnesses/witnesses_b4b7.json` — adjacency matrices for `LMPV_21_red`, `IND_21_red`, and `C_BEST_ERR2_n22`.
- `CHANGELOG.md` — version history.
- `CITATION.cff` — citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all archive files.

## Replay

From the unpacked archive root (Python 3 standard library only, no arguments required):

```bash
python3 -I -B verification/verify_ramsey_b4_b7_v1.py
python3 -I -B -O verification/verify_ramsey_b4_b7_v1.py
python3 -I -B verification/verify_ramsey_104.py
python3 -I -B -O verification/verify_ramsey_104.py
python3 -I -B verification/verify_ramsey_105.py
python3 -I -B -O verification/verify_ramsey_105.py
python3 -I -B verification/verify_ramsey_106.py
python3 -I -B -O verification/verify_ramsey_106.py
```

Note: The 22 SAT/DRAT proof certificates referenced in the manuscript are not bundled in this archive. All four scripts exit with code `2` on invalid command-line arguments.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25842537

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 140203 bytes, SHA-256 90be9b094099bcb6d58c661be2bce2681b558f012fce6da0941e200b861c7cd9. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25847696
