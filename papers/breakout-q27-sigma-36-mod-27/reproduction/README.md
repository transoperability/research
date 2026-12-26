# Breakout of Q_27(sigma)^36 mod 27, Exposure of Q_81(sigma)^36 mod 81, and Debut of Q_3(sigma)^37 Modulo 3^112 (v1.0.1)

- **Version:** 1.0.1
- **Date:** 25 December 2026
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Modulus:** `3^112 = 273892744995340833777347939263771534786080723599733441` (`M_D = 3^109`)

## Reproducing Verification
```bash
python3 -I -B verification/verify_mod273892744995340833777347939263771534786080723599733441_hexatriacontic.py
python3 -I -B -O verification/verify_mod273892744995340833777347939263771534786080723599733441_hexatriacontic.py
python3 -I -B verification/verify_mod273892744995340833777347939263771534786080723599733441_hexatriacontic.py --mutate 1
```
Expected result: `PASSED=84 FAILED=0`, `VERIFY_STATUS=PASS`, byte-identical dual-mode output, exit code `1` for `--mutate 1/2/3`, and exit code `2` for unknown or out-of-range arguments (`--mutate 99`, `--mutate x`, `--bogus`).

Concept DOI: https://doi.org/10.5281/zenodo.25540912
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25540913

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618305
