# Changelog

## 1.0.0 — 2026-12-16

- Initial public release.
- Complete pure-integer classification of all 12 equivalence classes of even-weight binary linear `[8, k_R, >= 4]` relation codes, identifying the unique self-dual `[8, 4, 4]` extended Hamming code `e_8` as the maximal-dimension class.
- Proved the four-unit half-rate `[20, 10, >= 3]` bound drop from `A_3 <= 46` to `A_3 <= 42` via the depth `D = 8` third-moment certificate.
- Established the unconditional analytic exclusion threshold `n_0(r = 11) = 33` for all binary linear `[n, n - 11, >= 3]` codes via the unit-per-depth ladder `n = 36, 35, 34, 33` at depths `D = 5, 6, 7, 8`.
- Proved that at `[25, 15, >= 3]`, `t = 28`, 11 of 12 `delta = 8` relation types are unconditionally excluded and `e_8` is the unique zero-slack survivor.
- Included deterministic pure-integer verifier `verification/verify_delta8_e8_r11.py` and SHA-256 checksum manifest.
