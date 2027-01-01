# Run Record — Version 1.0.2 (post-release review revision)

- **Manuscript:** *Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary*
- **Concept DOI:** `10.5281/zenodo.25445472` (previous v1.0.1 DOI: `10.5281/zenodo.25849299`, earlier v1.0.0 DOI: `10.5281/zenodo.25445473`)
- **Build tool:** `pdflatex` (3-pass deterministic build, `SOURCE_DATE_EPOCH=1798761600`, `TZ=UTC`, verified bit-identical across two independent clean builds)
- **PDF SHA-256:** `605f7be2a0b2473894df72b6afa2eecf04211a4ad5b5503f141f1e6b728ffe70` (8 pages, 160864 bytes)
- **Verifier checks (`verify_fibonacci_chamber.py` unchanged from v1.0.1):**
  - `python3 -I -S -B -W error verify_fibonacci_chamber.py` -> exit `0` (`ALL_CHECKS_PASSED: total_checks=90, full_rank_dets=12, fib_families=8, negative_controls=75`, zero warnings, zero floats, zero `assert` statements)
  - `python3 -I -S -B -O -W error verify_fibonacci_chamber.py` -> exit `0` (identical output under `-O`)
  - `python3 -I -S -B -W error verify_fibonacci_chamber.py --negative` -> exit `2` (cap-restricted obstruction at `d = 21, U = 12` caught)
  - `python3 -I -S -B -W error verify_fibonacci_chamber.py --bogus` -> exit `2` (fail-closed CLI)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25852496
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file fibonacci-chamber-complexity_1.0.2.pdf was typeset again with its DOI: 160864 bytes, SHA-256 605f7be2a0b2473894df72b6afa2eecf04211a4ad5b5503f141f1e6b728ffe70. SHA256SUMS lists the deposited bytes.
