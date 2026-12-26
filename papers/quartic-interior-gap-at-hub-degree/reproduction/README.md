# The Quartic Interior Gap at Hub Degree h = 8

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Concept DOI:** `10.5281/zenodo.25546386`
- **Previous version (v1.0.0):** `10.5281/zenodo.25546387`
- **Version:** 1.0.1
- **License:** CC-BY-4.0

## Summary

This revision (v1.0.1) addresses findings from post-release review of v1.0.0:

- Aligns the normalization constant in Section 1 with the verifier and Table 2: `C_i = sum_{d in D_i} (d - 1)`, so `C_1 = h + 2c - 2` and `C_2 = h + 2c - 1` (giving `C_1 = 34` and `R_1^(8,14)(3) = R_1^(8,14)(4) = 63/68`).
- Makes the `h = 7` exact-maximum proof fully self-contained for all `h >= 6` via the exact polynomial identities at `c = 2h` (`q_h^(1)(2h) = h(h^2 - 5h - 2) > 0` and `r_h^(1)(2h) = -2h(h+1)(h^3 - 4h^2 - 37h - 14) < 0` for all `h >= 9`, with `r_8^(1)(14) = 0` and `r_8^(2)(14) < 0`), plus self-contained `h = 6` certificate verification (`20/20` strictly positive).
- Proves strict ascent for all `a >= 4` inside all seven `h = 8` gap pairs (`min(P[1:]) > 0` and `P(1) > 0`), confirming the global minimum is at `a_hat = 4` (and at `a = 3, 4` for the tie `(8,14)`).
- Explicitly writes out the `cert_poly` certificate construction in Section 3, corrects the heuristic `c^2` coefficient of `r_h^(1)` to `-h(h-1)(h+4)c^2`, notes that the lower island vanishes at `h = 11` (`I_11 = {13..96}`, `r_11^(1) <= 0` on `{13..28}`), adds strict CLI validation and `--negative` trap to `verify_h124.py`, and corrects the Concept DOI label (`10.5281/zenodo.25546386`).

## Verification

Run the pure standard-library verifier in isolated mode:

```bash
python3 -I -S -B verify_h124.py
python3 -I -B -O verify_h124.py
python3 -I -S -B verify_h124.py --negative   # mutates tie 63/68 -> 63/67 (exits 1)
python3 -I -S -B verify_h124.py --bogus      # unknown flag guard (stderr usage, exits 2)
```

Expected output tail: `STATUS=PASS` with `errors=0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25611192
