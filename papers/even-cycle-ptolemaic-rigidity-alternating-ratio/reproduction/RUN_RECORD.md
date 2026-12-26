# Verification Run Record — Even-Cycle Ptolemaic Rigidity (Version 1.0.5)

- **Document**: `evencycle_rigidity_1.0.5.pdf` (12 pages, A4, 3-pass `pdflatex`, zero warnings, zero overfull boxes)
- **Source**: `main.tex`
- **Verifier**: `verify_evencycle_rigidity.py` (Python 3.11.2, pure exact `fractions.Fraction` / integer arithmetic, 0 floats, 0 `assert` statements)

## Dual-Mode Verification Results

1. **Standard strict mode** (`python3 -I -S -B -W error verify_evencycle_rigidity.py`):
   - Exit code: `0`
   - Stdout: `4780` bytes, Stderr: `0` bytes
   - Suites 1–11: `ALL CHECKS PASSED.`
2. **Optimized strict mode** (`python3 -I -S -B -W error -O verify_evencycle_rigidity.py`):
   - Exit code: `0`
   - Byte-identical stdout to standard mode (`4780` bytes), Stderr: `0` bytes
3. **Negative-control tamper check** (`python3 -I -S -B -W error verify_evencycle_rigidity.py --negative`):
   - Exit code: `2` (expected non-zero failure on intentional tamper)

## Suite 11 Summary (Exact $\mathbb{R}^6$ Counterexample)

- Constructed 6-dimensional polytope $K \subset \mathbb{R}^6$ with all 15 coordinate 2-plane projection areas $P_{ij}(K) \in \{1/2, 1\}$.
- Exact Gram matrix $[[24, 73/2], [73/2, 284]]$ with $\det = 21935/4 > 0$ and symmetric inertia $(n_+, n_-, n_0) = (2, 0, 4)$, confirming that the $n=4$ complementation-duality reduction of Proposition 5.2(i) does not extend to $n=6$.

## Verifier Output Excerpt (Tail)

```text
  k=4 (n=8): all 1568 ordered (i!=j) x unordered {a,b} pairs match exactly [PASS]
  k=5 (n=10): all 4050 ordered (i!=j) x unordered {a,b} pairs match exactly [PASS]

[10] Flat-body triangle violation (R^4) & R^6 metric-barrier counterexamples (Proposition 5.2(ii)):
  R^4 dim-2 flat zonotope: all P_ij > 0, P_01=1 > P_02+P_21=3/100, Ptolemaic=True [PASS]
  R^6 K_flat (G = A B): rank=4, P_ij>0, tri_viols=6, alpha in [1915730398689/1000000000000, 191573039869/100000000000), min_m R_m^2 > (a_hi+1/a_hi)^2 [PASS]
  R^6 K_full ([10^6 G | I_6]): rank=6, P_ij>0, tri_viols=6, alpha in [1915730398689/1000000000000, 191573039869/100000000000), min_m R_m^2 > (a_hi+1/a_hi)^2 [PASS]

[11] Exact R^6 non-Lorentzian 2-D projection-area counterexample (Section 1):
  R^6 polytope K: all P_ij in {1/2, 1}, Gram=[[24, 73/2], [73/2, 284]] (det=21935/4 > 0), inertia=(2, 0, 4) [PASS]

ALL CHECKS PASSED.
```

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25614503
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
