# Changelog

## Version 1.0.3 (2026-12-26)
- Unified version metadata to Version 1.0.3 across `main.tex`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `CHANGELOG.md`, `RUN_RECORD.txt`, `manifest.json`, and `SHA256SUMS.txt`, listing the full superseded chain (v1.0.2 `10.5281/zenodo.25643618`, v1.0.1 `10.5281/zenodo.25641250`, v1.0.0 `10.5281/zenodo.25397192`) alongside Concept DOI `10.5281/zenodo.25397191`.
- Rebuilt `manifest.json`, `RUN_RECORD.txt`, `README.md`, `REPRODUCE.md`, and single inner `SHA256SUMS.txt` directly from the final deterministic `pdfTeX-1.40.24` artifacts to guarantee 100% byte-size, SHA-256, and producer parity.
- Removed organization tokens from `pdfkeywords`, visible `Keywords`, and `CITATION.cff` (8 exact topical keywords matching verbatim), and unified all three author portal URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`).
- Strengthened Proposition 1.1 with the exact minimum distance `d = 6` and exact weight-6 count `A_6 = 2,028,096` (certified by disjoint triple-sum hashing on the 192-point Sidon set), and added the `m = 9` row (`[284, 266, 6]`, `n_0(18) >= 285`, citing Grauman and Sobolev) to Table 1 and Open Question (1).
- Pulled the explicit definitions of `S_3` and `ub_eps` from `build_case1_int` directly into Section 3 and clarified the `8 + 8 = 16` bivariate polynomial breakdown.

## Version 1.0.2 (2026-12-26, Zenodo 25643618)
- Corrected References [2]–[3] (Grauman `arXiv:2612.35052` and Grauman–Sobolev `arXiv:2612.18678`), added the 70-check breakdown, added `--mutate` Sidon collision control, and documented `C_1` provenance and finiteness of `n_0(2m)`.

## Version 1.0.1 (2026-12-26, Zenodo 25641250)
- Retracted Version 1.0.0 Theorems 1.1–1.2, certified the 192-point Czerwinski–Pott Sidon counterexample (`n_0(16) >= 193`), and preserved the internal coset-floor algebraic sieve identities.

## Version 1.0.0 (2026-12-19, Zenodo 25397192)
- Initial release (retracted coding-theory bounds superseded by the correction series).
