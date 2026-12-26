# Clean-Room Verification & Build Record — v1.0.1

- **Manuscript:** Well depths and relaxation rates in the Schlögl model (v1.0.1)
- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Version DOI:** https://doi.org/10.5281/zenodo.25221618
- **Concept DOI:** `10.5281/zenodo.25141140`
- **Prior Version DOI (v1.0.0):** `10.5281/zenodo.25141141`
- **Lean 4 Status:** Not included in this release; verification is performed analytically and via standalone pure-integer Python 3.9+ exact arithmetic.

## 1. Pure-Integer Exact Rational Verification (Dual-Mode)

Commands:
```bash
python3 -I -B verification/verify_schlogl_bistability.py
python3 -I -B -O verification/verify_schlogl_bistability.py
```

Observed output (byte-identical across standard and `-O` modes, exit code `0`):
```text
SCHLOGL_BISTABILITY_PASS thm1=41 thm2=42 thm3=4 thm4=9 baseline_checks=4 rejection_checks=3 floats=0 divs=0 asserts=0 eval_exec=0
```

## 2. Rebuilding the paper

Commands:
```bash
cd paper
tectonic -X compile --untrusted main.tex
```

The archived paper/main.pdf is identical to the companion PDF. A fresh build can differ in timestamps.
