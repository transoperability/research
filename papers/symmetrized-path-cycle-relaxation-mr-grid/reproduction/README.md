# The symmetrized path/cycle relaxation for MR grid codes stops at K_m = floor((m+3)/2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Version: 1.0.0 (2026-12-25)

## Summary

This package contains a short mathematical note proving James Kurz's conjecture (arXiv:2612.39280v1, Remark 4.2) that the S_m-symmetrized linear system (3) has an integral solution at cutoff K_m = floor((m+3)/2) for every m >= 3, via an explicit Catalan-type closed form.

- `paper/main.tex`: LaTeX source of the manuscript.
- `paper/main.pdf`: Compiled 6-page A4 PDF (3-pass `pdflatex`, 0 errors/warnings/overfull/underfull).
- `code/check_independent_kmbarrier.py`: Independent exact-rational (`fractions.Fraction`, standard library only) verifier using bitmask enumeration without counting formulas (`failures 0`, `19.4 s`).
- `code/check_independent_kmbarrier.out`: Captured output of the independent verifier.
- `code/verify_kurz_2612_39280_km_barrier.py`: `(j,c)`-aggregate verifier in Python (`60/60`, exit code `0`).
- `code/verify_kurz_2612_39280_km_barrier.c`: Same `(j,c)`-aggregate algorithm in C99 (compiles cleanly with `-O2 -std=c99 -Wall -Wextra -Werror`; stdout byte-identical to Python output).
- `code/kurz_2612_39280_km_barrier.lean`: Lean 4 (core `Init` only, no Mathlib) companion file covering binomial identities, the Theorem 3 elimination step, the two integrality identities, and cases `r = 3, 4, 5` (does not formalize counting formulas or the full Theorem 1; Lean was not re-run in the local environment that built this PDF).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 code/check_independent_kmbarrier.py
python3 code/verify_kurz_2612_39280_km_barrier.py > /tmp/py.out
gcc -O2 -std=c99 -Wall -Wextra -Werror code/verify_kurz_2612_39280_km_barrier.c -o /tmp/verify_c
/tmp/verify_c > /tmp/c.out
diff -u /tmp/py.out /tmp/c.out
sha256sum -c SHA256SUMS
```

All Python scripts use only the Python standard library and make no `os` imports.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626342
