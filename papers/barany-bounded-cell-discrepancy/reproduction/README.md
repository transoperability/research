# Exact Bounded-Cell Discrepancy and Sharper Crossing-Discrepancy Bounds for Planar Line Arrangements (1.0.1)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com/` · `https://www.transoperability.org/`)
**Status:** Preprint candidate (builds on v1.0.0 `https://doi.org/10.5281/zenodo.25551322`)

## Repository Layout
- `paper/main.tex`, `paper/main.pdf`: A4 manuscript (2-pass `pdflatex`, 0 errors).
- `verification/verify_barany_2609_discrepancy_6zero.py`: Pure-integer verifier for Theorem 1, Theorem 2, Remark 2, and Valtr's $n=5$ count.
- `verification/verify_bravo_lm10_barany_discx_half_n_6zero.py`: Pure-integer verifier for Theorem 3 (`disc_X(n) >= ceil((n-2)/2)` and `disc_X(5) = 2`).
- `verification/verify_barany_2609_discrepancy.c`, `verification/verify_bravo_lm10_barany_discx_half_n.c`: ISO C99 verifiers (`gcc -std=c99 -Wall -Werror -O2`).
- `proof_files/Barany2609DiscrepancyExact.lean`, `proof_files/BravoLM10BaranyDiscXHalfN_Node1Verified.lean`: Pure `Init` Lean 4.35.0 proof sources formalizing integer-arithmetic consequences of the geometric hypotheses (not re-executed in this build environment).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Commands
```bash
sha256sum -c SHA256SUMS
python3 -B verification/verify_barany_2609_discrepancy_6zero.py
python3 -B verification/verify_bravo_lm10_barany_discx_half_n_6zero.py
```

Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25551322

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25607536
