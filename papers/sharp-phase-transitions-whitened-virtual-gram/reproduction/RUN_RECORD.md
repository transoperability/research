# Run Record — 1.0.0 (December 18, 2026)

- Build environment: `Python 3.11.2` (stdlib only: `fractions`, `sys`)
- PDF build: `pdflatex` 3-pass, A4, 5 pages, 0 warnings, 0 overfull hboxes, 0 errors
- `INTAKE-W2-B01_1.0.0.pdf` SHA-256: `3d2f3dcccb2aa14aaf8465358dc4c331a51474e1f5452d78d146c39dbbca8797`

## Bundled Verified Sources (Unaltered)
- `SharpPairBlindObstructionPhaseDiagram.lean`: `bbcbd59b22ab64f88bb6ae4181a9fb6ff8df7f0572ba39c856d86a5cb98db6f8`
- `verify_sharp_pair_blind_obstruction_phase_diagram.py`: `24296c4e39f06c633671a5b92d9e3f8972e86316cd1168db54c6686d3953f6ee`
- `WhitenedLocalizedVirtualGramTransfer.lean`: `95e804485213c437dcfcfc625af6bb0b41e118ae224fdadeddb93b78e23a02d5`
- `verify_whitened_localized_virtual_gram_transfer.py`: `bf98db56e4db68dd33af92bd6c124e91c8e011f4d067300b8cc495ccf2af6281`
- `SingularPhaseEvenOddClarkCompression.lean`: `5344ab45633ce6017d88f9c6f4240f001761b6816f999e77bca732d2d4945b59`
- `verify_singular_phase_even_odd_clark_compression.py`: `919fccf391013d0d553dc23d3662fd44de5aebaeb4cc6c90c9e01eeffb2514a4`

## Dual-Mode Replay Summary (Live)
- Module 1 (`verify_sharp_pair_blind_obstruction_phase_diagram.py`): `6,424 / 6,424 PASS`, `DUAL_MODE_DIFF=0`, `--negative RC=1`
- Module 2 (`verify_whitened_localized_virtual_gram_transfer.py`): `92 / 92 PASS`, `DUAL_MODE_DIFF=0`, `--negative RC=1`, `new_N=[55,86,200,247,364,601]`
- Module 3 (`verify_singular_phase_even_odd_clark_compression.py`): `750 / 750 PASS`, `DUAL_MODE_DIFF=0`, `--negative RC=1`
- Total exact checks: `7,266 / 7,266 PASS`

## Prior Art Channel Record (2026-12-18)
- Searched: `arXiv`, `OpenAlex`, `Zenodo`
- Not searched: `Google Scholar`, `Semantic Scholar`, `MathSciNet`
- Result: no prior result found in the sources we searched.

## 1.0.0 Diff-Only Polish (2026-12-18)
- Aligned Lean 4 theorem declaration count to exact AST count: 23 + 8 + 13 = 44 (Module 1 has 23 theorem declarations including 18 main).
- Completed venue/date metadata for Reference [2] (S. Treil, KIAS CA16 Lecture Slides, March 7, 2016) and Reference [3] (W. T. Ross, University of Richmond Lecture Notes, undated PDF).
- PDF SHA-256: `696607581b70eb169193d8de322951fee52651158e49274fba61040b4ead5f98`
- All 3 Lean 4 sources and 3 Python verifiers are bit-for-bit identical to 1.0.0.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25406452
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
