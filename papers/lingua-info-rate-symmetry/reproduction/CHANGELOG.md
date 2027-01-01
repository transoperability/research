# Changelog

## 1.0.4 (2027-01-01)

Building on public Version `1.0.3` (`doi:10.5281/zenodo.25867015`):

- **Version bump & metadata synchronization**: Incremented release version to `1.0.4` across `paper/main.tex`, `CITATION.cff`, `CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, archive folder/filename, and `SHA256SUMS`.
- **Layout, date consistency, disclosure, and verifier hygiene**: Confirmed explicit A4 page geometry (`a4paper`), standardized cover date (`January 1, 2027 (first published December 2, 2026)`) and page-16 source-check date (`December 2, 2026`), standardized the unnumbered `Use of AI tools.` paragraph immediately before References, and preserved direct `import replay_udhr` in `verification/verify_lingua_ir.py` (zero `exec`/`compile`/`eval`).
- **Unchanged mathematical, empirical, and baseline artifacts**: Preserved all theorems, proofs, tables, `inputs/InfoRateData.csv`, `inputs/PRESEAL.md`, `inputs/PRESEAL.sha256`, `witnesses/lingua_ir_symmetry_results.json`, and `verification/LinguaInfoRateSymmetry.lean` unchanged.

## 1.0.3 (2027-01-01)

Published on Zenodo as `doi:10.5281/zenodo.25867015`. Following post-release review:

- **Proposition 1 & Abstract scope**: Restricted the "if and only if" equality conditions in Proposition 1 to `0 < p_init < 1`, stated the `p_init = 1` and `p_init = 0` endpoint behaviors explicitly (with `0 0 1 1` and `0 1` witnesses), scoped attainability to the exhibited binary regimes (`p_init = 1/2` and `p_init = 1`), and narrowed the abstract wording accordingly.
- **Section 6 sensitivity-grid disclosure**: Explicitly identified the four non-UDHR onset fractions (`0.65` for Mandarin, Cantonese, and Thai; `0.36` for Japanese) as modeling scenario assumptions rather than corpus measurements, and marked the resulting CV range (`0.1288`--`0.1312`) as conditional on them.
- **Equal-language and equal-speaker robustness (Table 2 & `verify_lingua_ir.py`)**: Added equal-language-weighted CV (`0.1395 -> 0.0845` overall; `0.0853 -> 0.0925` in the 7 dictionary languages; `0.1662 -> 0.0725` in the 10 running-text languages; `0.0858 -> 0.1085` in the 3 MULTEXT languages; `0.1505 -> 0.0829` in the 14 other languages) and equal-speaker-weighted CV (`0.1631 -> 0.1240` overall; `0.1153 -> 0.1223` in dictionaries; `0.1417 -> 0.1544` in MULTEXT), confirming both dispersion reversals survive weighting changes.
- **Section 7 limit 5 alignment**: Aligned the closing sentence of limit 5 (mean-rate shift versus cross-language dispersion) with Table 2 and Section 4 so that the dictionary and MULTEXT dispersion reversals are attributed to language-subset properties that persist under equal-language and equal-speaker weighting rather than to non-uniform weighting.
- **Section 5 & Section 3 clarity**: Disclosed offline UDHR witness replay directly at the start of Example 2, added the explicit `(n = 13 languages; p_init is the orthographic proxy defined above)` qualifier to the correlation display, and added a one-line positive-homogeneity remark connecting Theorem 2 to positive real lists.
- **Verifier hardening & build parity**: Upgraded `verification/verify_lingua_ir.py`, `verification/verify_boundary_reset_limits.py`, and `verification/replay_udhr.py` to fail-closed `argparse` CLI parsing (unknown flags exit `2`) with `--negative` invariant-violation checks (exit `1`), removed the placeholder page-1 DOI line, added a title-of-record disambiguation note and Build Parity section in `README.md`, and synchronized exact PDF page counts and SHA-256 digests across `README.md`, `RUN_RECORD.md`, and `SHA256SUMS`.
- **Layout, disclosure, and verifier hygiene**: Set explicit A4 page geometry (`a4paper`), standardized the cover date format (`January 1, 2027 (first published December 2, 2026)`), standardized the unnumbered `Use of AI tools.` paragraph immediately before References, and replaced dynamic `exec(compile(...))` loading of `replay_udhr.py` inside `verification/verify_lingua_ir.py` with a direct module import.
- Preserved `inputs/InfoRateData.csv`, `inputs/PRESEAL.md`, `inputs/PRESEAL.sha256`, and `verification/LinguaInfoRateSymmetry.lean` byte-identical from `1.0.1` and `1.0.2`.

## 1.0.2 (2026-12-17)

- Added Proposition 1 in Section 2 establishing upper and lower bounds on \(H_{\mathrm{w}}-H_{\mathrm{u}} = L_{\mathrm{onset}} - G_{\mathrm{bnd}}\), proving that `01 10 01 10` attains the balanced-onset binary lower bound \(-1/2\), and demonstrating a same-length, same-\(p_{\mathrm{init}}\) sign reversal on `00 01 11 10` (\(H_{\mathrm{b}}=1/2 < H_{\mathrm{u}} = 2 - \frac{3}{4}\log_2 3 < H_{\mathrm{w}}=1\), \(H_{\mathrm{w}}-H_{\mathrm{u}} \approx +0.1887\)).
- Added Table 1 comparing all four benchmark cyclic regimes (`01 10 01 10`, `01 01 01 01`, `00 01 11 10`, `0 1`).
- Expanded Section 7 into a five-point structural analysis and Table 5 distinguishing the idealized cyclic reset mechanism from real language data.
- Added Section 8 (`Open questions`) before `Acknowledgements`.
- Added standalone verifier `verification/verify_boundary_reset_limits.py`.
- Published on Zenodo as `doi:10.5281/zenodo.25421432`.

## 1.0.1 (2026-12-09)

- Corrected the positive-covariance contraction witness and aligned `paper/main.tex`, `verification/LinguaInfoRateSymmetry.lean`, and `certificates/lingua_ir_proof.md`.
- Published on Zenodo as `doi:10.5281/zenodo.24981051`.

## 1.0.0 (2026-12-02)

- Initial public release with Lean 4 formalization, Python replay, and UDHR character-level decomposition.
