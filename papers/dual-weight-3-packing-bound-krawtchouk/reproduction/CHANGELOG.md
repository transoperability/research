# Changelog

## Version 1.0.2 (2026-12-26)
- Rebuilt `manifest.json`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, and `SHA256SUMS.txt` directly from the final deterministic `pdfTeX-1.40.24` build artifacts to guarantee 100% byte-size, SHA-256, and metadata parity.
- Corrected the bibliography title of `JungTwelveSix` (`doi:10.5281/zenodo.25421618`) to its exact published title: *The Odd-Locality Sum-Free Third-Moment Barrier and Analytic Exclusion of [12,6,>=3] from Binary Linear Fixed-Point Codes*.
- Added a one-sentence convexity justification in Section 5 explaining why the LP candidate slope set (`beta = 2`, `beta = 0`, and all chord slopes joining `3 <= j_1 < j_2 <= W`) is complete.
- Narrowed Open Question (3) to the first exact separation point `m = 15` (`n = 18`, general ceiling 7 vs. strict ceiling 6), framing `(n, k) = (18, 7)` as the first branch where the strict codimension-3 refinement can become decisive.
- Unified author portal URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`) across `paper/main.tex`, `README.md`, and `CITATION.cff`, and clarified the Figure 1 caption to explicitly reference Theorem 2.1 and the weight ceiling `W = 8`.

## Version 1.0.1 (2026-12-26, Zenodo 25645206)
- Added explicit Hall vs. injective dual weight-3 packing relation, LP optimality certification across all seven affine majorants plus NC3 boundaries `(12, 5)` and `(13, 6)`, and deterministic pure-integer verification outputs.

## Version 1.0.0 (2026-12-26, Zenodo 25640375)
- Initial release establishing purely algebraic Krawtchouk linear obstructions through order twelve and proving `Fix_max^lin(11) = 16` and `Fix_max^lin(12) <= 32`.
