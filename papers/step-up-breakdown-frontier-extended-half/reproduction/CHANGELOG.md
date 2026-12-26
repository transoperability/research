# Changelog

## Version 1.0.1 (2026-12-22)

Following post-release review, the following targeted corrections were applied (`verify_h133.py` and `fig1_h133.png` are unchanged from v1.0.0):

- **Section 1 (Introduction), asymptotic limit:** Corrected the `c^3`-scaled limit of `(-1)^m Δ^m (k g_c + f_{c-k,c})(2)` as `c -> ∞` from `(k+1)(k+4)` (with "higher power for `m ≥ 4`") to `k(k+1)(k+4)` for `m = 3` and `2k(k+1)` for every `m ≥ 4` (both positive for `k ≥ 1`).
- **Section 1 (Introduction), `m = 1` domain:** Restricted the statement `k_max(m) = 0` to `3 ≤ m ≤ 5` and noted the degenerate `m = 1` identity `(-1)Δ^1(k g_c + f_{c-k,c})(2) = -k(k+1)(2c-k)/(c(c-1)(c+4)) < 0` for all `c ≥ k+2`.
- **Bibliography & metadata:** Corrected Concept DOI in `README.md` to `10.5281/zenodo.25463835`, removed the mismatched concept DOI from `[jung2026h132]`, updated version metadata to `1.0.1` (`2026-12-22`) in `main.tex`, `CITATION.cff`, and `README.md`, and added `CHANGELOG.md`.
