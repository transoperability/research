# Changelog

## 1.0.5 (2026-12-21)
- Post-release review patch (all 4 Python verification scripts, `lean/StabilizerN2SignProduct.lean`, Theorem 2 and its proof, the `XZX` witness, and the `h_{[m]} = -I` sharp boundary are byte-identical to 1.0.4):
  - Clarified in the Abstract, Section 1, Remark 3, and Section 5 that the exhaustive `76/30` single-qubit four-factor Hermitian phase relaxation check evaluates `g(r) = h_{empty} h_{0}^{r_0} h_{1}^{r_1} h_{01}^{r_0 r_1}` on a cube with `q=4` (`m=3`, third bit idle, so every replica sign occurs twice).
  - Noted explicitly in Remark 3 that on the literal `m=2` cube, the sign product is `+1` whenever `h_{0,1} = +I` (22 Hermitian assignments, all commuting), while admitting `h_{0,1} != +I` gives 6 of 76 assignments with product `-1` (for example `(I, X, Z, X)`).
  - Updated version date to `Version 1.0.5, 21 December 2026` in `paper/main.tex` and `version: "1.0.5"` in `CITATION.cff`, and refreshed `RUN_RECORD.txt` and `SHA256SUMS`.
  - Scrubbed legacy internal tags from `CHANGELOG.md` and `RUN_RECORD.txt`.
  - Recompiled `paper/main.pdf` via 3-pass `pdflatex` (`pdfTeX-1.40.24`, 10 pp., US Letter, 494,343 bytes, SHA-256 `c27421e53b2ea9097e549fcd3a09ea1e7abc6bfae681b0f151b5592eef32b597`).

## 1.0.4 (2026-12-18)
- Editorial art pass for the original authors (mathematics, all 4 Python verification scripts, and `lean/StabilizerN2SignProduct.lean` are byte-identical to 1.0.3):
  - Refined Section 1 opening around the Akella--Iizuka--Miyata conjecture, the one-line `XZX = -Z` sign-cancellation mechanism, and the finite-case closure of `[[4,2,2]]` distillation uniqueness.
  - Added a decisive one-line mechanism summary right before the slice-sum proof of Theorem 2.
  - Sharpened Open Question 1 (n=3 counting argument) with a concrete starting point (`q=4, n=3` toric-code stabilizer sector mod 3).
  - Updated `Previous version:` line to cite `10.5281/zenodo.25371489` (Version 1.0.3; earlier: `10.5281/zenodo.25337246`, v1.0.2; `10.5281/zenodo.25326384`, v1.0.0).
  - Standardized `Use of AI tools.` paragraph to the fixed house sentence.
  - Retained all 8 keywords (`stabilizer codes, quantum error correction, magic-state distillation, two-replica sign cancellation, B2AGI, Transoperability, Theory of Transoperability, ToT`).
  - Recompiled `paper/main.pdf` via 3-pass `pdflatex` (`pdfTeX-1.40.24`, 10 pp., US Letter, 493,583 bytes, SHA-256 `55f8a7fea2b71def9622cce09cc7f301541cdefac82b60c9ba257c4879b3937d`).

## 1.0.3 (2026-12-18, Zenodo 25371489)
- Prior accepted release with 8 keywords, verified exact-rational Python scripts, and externally replayed Lean 4 formalization.

## 1.0.2 (2026-12-17, Zenodo 25337246)
- Published lineage predecessor.

## 1.0.0 (2026-12-17, Zenodo 25326384)
- Initial public release.
