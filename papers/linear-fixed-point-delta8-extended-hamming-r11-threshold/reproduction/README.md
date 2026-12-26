# The delta = 8 Even-Weight Relation Code Classification, the Self-Dual [8,4,4] Extended Hamming Bottleneck, Half-Rate [20,10,>=3] Bound Drop to A_3 <= 42, and Analytic Exclusion of [33,22,>=3] at Redundancy r = 11

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID**: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: 1.0.0 (2026-12-16)
- **Keywords**: B2AGI; Transoperability; Theory of Transoperability; ToT; binary linear codes; third-moment sieve; extended Hamming code; relation codes; parity-check matrices

## Contents

- `paper/main.tex` — Complete LaTeX source of the manuscript (5 pages, A4).
- `paper/main.pdf` — Compiled manuscript PDF.
- `verification/verify_delta8_e8_r11.py` — Pure-integer, argument-free, read-only standard-library Python verifier reproducing all 12 even-weight `[8, k_R, >= 4]` relation code equivalence classes, the half-rate `[20, 10, >= 3]` bound drop `A_3 <= 42`, the analytic exclusion of all `n >= 33` at `r = 11`, and the `[25, 15, >= 3]` `t = 28` self-dual `[8, 4, 4]` bottleneck.
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `SHA256SUMS` — Release metadata, citation, license, and SHA-256 manifest.

## Verification

Run the standalone standard-library verifier from the package root:

```bash
python3 -I -B verification/verify_delta8_e8_r11.py
python3 -I -B -O verification/verify_delta8_e8_r11.py
sha256sum -c SHA256SUMS
```

Both Python invocations produce identical deterministic output ending in `ALL_CHECKS_PASSED`, using strictly exact integer arithmetic with no external dependencies, no floating-point arithmetic, and no assertion-dependent checks.

## License

Dual-licensed under CC BY 4.0 (manuscript and documentation) and MIT (verification software). See `LICENSE`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25310890
