# Exact Extinction of the Lower Switching Island at Hub Degree h = 11

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Concept DOI:** doi:10.5281/zenodo.25546393
- **Previous Version (1.0.0) DOI:** doi:10.5281/zenodo.25546394
- **Version:** 1.0.1
- **Date:** 2026-12-24
- **License:** CC-BY-4.0

## Summary

Proves unconditionally that h_0 = 11 is the exact extinction threshold for the lower island of isolated degree-2 inclusion switching across all hub degrees h >= 11:

- Closed-form parabolic windows: I_h^(1) = {h+2,...,h^2-2h-3} for all h >= 8, I_h^(2) = {h+2,...,h^2-2h-1} for all h >= 7.
- Empty common window for h <= 5 (D_2 alone opens at h = 5 on {9,10,11,12}).
- Exact h^3 cancellation at c = h+2 and single-crossing Descartes expansion in s = c - h - 2 >= 0, t = h - 11 >= 0 proving r_h^(i)(h+2) < 0 and a unique positive crossing c_+(h) on c >= h+2 for every h >= 11.
- All-positive shifted polynomials at the upper endpoint c = h^2 - 2h - 3 in t = h - 11 >= 0 proving upper-island survival for every h >= 11.
- Complete four-regime phase diagram and exhaustive full-window integer tie scan over 6 <= h <= 100 confirming (8,14) is the unique tie for r_h^(1) in I_h^(1) and zero ties for r_h^(2) in I_h^(2).

## Verification

Run the pure standard-library verifier in isolated mode:

```bash
python3 -I -S -B verify_h125.py
python3 -I -B -O verify_h125.py
python3 -I -B verify_h125.py --negative   # expected exit code 1
```

Expected output tail: `checks=1707 errors=0 STATUS=PASS` (`scanned1=322804`, `scanned2=322998`, `ties1_h<=100=[(8, 14)]`, `ties2_h<=100=[]`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25611525
