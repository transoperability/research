# Changelog

## 1.0.5 (2026-12-17)
- Added Proposition 1 (`prop:completion-stabilization`): proved the all-order co-occurrence-preservation criterion for one-step stabilization of symmetric completion, applied it to `Q^{stb,sym}`, and proved that `{0,3}` is the unique stage implicit conflict of `H`, giving `stg(H^{stg,sym}) = S_8 U {{0,1,2}}` with `stb(H^{stg,sym}) = empty` and one-step stabilization (persisting under `H + I`).
- Upgraded the standalone dual-mode Python verifier (`verification/verify_witnesses_536_105rc1.py`) to verify Proposition 1 on `Q`, `H`, `Q+I1`, and `H+I1`, with 8 negative controls active under both `-I -B` and `-I -B -O`.
- Compiled 3 passes of `pdflatex` (17 pages, US Letter, 0 warnings, 0 overfulls) and sealed `SHA256SUMS`.

## 1.0.4 (2026-12-17)
- Restored the verified v1.0.2 baseline Zenodo DOI (`doi:10.5281/zenodo.24981600`) in place of the placeholder string.
- Incorporated the v1.0.3 literature updates (`[ten]` and `[seven]`) and clarified in Theorem 3 that `{2,6}` is the unique implicit conflict in `Q` with respect to `stb(Q)`.
- Upgraded the standalone dual-mode Python verifier to verify `Q`'s unique implicit conflict, one-argument isolated paddings `P+I1` (`n=8`), `Q+I1` (`n=9`), `H+I1` (`n=9`), and 6 negative controls under `-I -B` and `-I -B -O`.

## 1.0.3 (2026-12-14)
- Added `pdftitle` and `pdfauthor` to `\hypersetup`, `\IfFileExists{xurl.sty}` fallback, and dual-mode Python verifier.
