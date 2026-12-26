# Free-Exterior Analytic Deprojection for Spherical Mass-Sheet and Force Identifiability

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
**Version:** 1.0.0 | **DOI:** `doi:10.5281/zenodo.25546366` | **License:** CC-BY-4.0

## Contents

- `Jung_2026_free-exterior-analytic-deprojection.pdf` — Typeset manuscript (6 pages, A4).
- `paper/main.tex` — Complete LaTeX source.
- `verification/verify_free_exterior_analytic_deprojection.py` — Standalone Python 3 verification script (standard library only: `fractions`, `hashlib`, `json`, `math`, `sys`; zero `cmath`, zero `float()`, zero `assert`).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Deterministic verification log and checksums.
- `SHA256SUMS.txt` — SHA-256 manifest for all files in this package.

## Verification

Run the standalone verification script in isolated deterministic modes (stdout-only, zero filesystem writes):

```bash
python3 -I -S -B -W error verification/verify_free_exterior_analytic_deprojection.py
python3 -O -I -S -B -W error verification/verify_free_exterior_analytic_deprojection.py
```

Expected output (byte-identical across modes, exit code `0`, empty stderr):

```text
VERIFICATION_STATUS=PASS
PASSED=53/53 FAIL=0
JSON_SHA256=d141fcfbc52970ec58373b3a0182c84e6fd45e171b83f81d0ad0dbcd620e0ef5
```

To verify the deliberate failure trap (exit code `2`):

```bash
python3 -I -S -B -W error verification/verify_free_exterior_analytic_deprojection.py --negative
```

### Numerical Precision Note

All algebraic, rational-root arcsine, power-law phase, and calibration cancellation checks are executed in exact rational arithmetic (`fractions.Fraction`). The remaining checks—composite Simpson quadrature of the truncated Abel shell inverse on the upper real boundary, complex-plane branch evaluations via real-arithmetic `_csqrt`/`_cexp` (replacing `cmath` bit-for-bit), and fourth-order Runge--Kutta integration of the bounded exponential-taper ODE—inherently operate on transcendental floating-point quantities and therefore use floating-point literals with zero `float()` calls and zero `assert` statements.

## Integrity

Verify package checksums from inside the unpacked top-level directory:

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546366
