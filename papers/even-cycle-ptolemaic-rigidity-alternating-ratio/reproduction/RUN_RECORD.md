# Verification Run Record — Even-Cycle Ptolemaic Rigidity (Version 1.0.6)

- **Date**: 2026-12-25
- **Document**: `evencycle_rigidity_1.0.6.pdf` (12 pages, A4, 3-pass `pdflatex`, 0 warnings, 0 overfull/underfull boxes)
- **Source**: `main.tex`
- **Verifier**: `verify_evencycle_rigidity.py` (Python 3, pure exact `fractions.Fraction` / integer arithmetic, 0 floats, 0 `assert` statements)

## Dual-Mode Verification Results

1. **Standard strict mode** (`python3 -I -S -B -W error verify_evencycle_rigidity.py`):
   - Exit code: `0`
   - Stdout: `4780` bytes, Stderr: `0` bytes
   - Suites 1–11: `ALL CHECKS PASSED.`
2. **Optimized strict mode** (`python3 -O -I -S -B -W error verify_evencycle_rigidity.py`):
   - Exit code: `0`
   - Byte-identical stdout to standard mode (`4780` bytes), Stderr: `0` bytes
3. **Negative-control tamper check** (`python3 -I -S -B -W error verify_evencycle_rigidity.py --negative`):
   - Exit code: `2` (expected non-zero failure on intentional tamper)

## Suite 11 Summary (Exact $\mathbb{R}^6$ Counterexample)

- Constructed 6-dimensional polytope $K \subset \mathbb{R}^6$ with all 15 coordinate 2-plane projection areas $P_{ij}(K) \in \{1/2, 1\}$.
- Exact Gram matrix $[[24, 73/2], [73/2, 284]]$ with $\det = 21935/4 > 0$ and symmetric inertia $(n_+, n_0, n_-) = (2, 0, 4)$, i.e. two positive and four negative eigenvalues, confirming that the $n=4$ complementation-duality reduction of Proposition 5.2(i) does not extend to $n=6$.

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25650109
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
