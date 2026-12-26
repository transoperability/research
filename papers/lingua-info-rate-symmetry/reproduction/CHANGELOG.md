# Changelog

## 1.0.2 (2026-12-17)

- Added Proposition 1 in Section 2 establishing sharp upper and lower bounds on \(H_{\mathrm{w}}-H_{\mathrm{u}} = L_{\mathrm{onset}} - G_{\mathrm{bnd}}\), proving that `01 10 01 10` attains the balanced-onset binary lower bound \(-1/2\), and demonstrating a same-length, same-\(p_{\mathrm{init}}\) sign reversal on `00 01 11 10` (\(H_{\mathrm{b}}=1/2 < H_{\mathrm{u}} = 2 - \frac{3}{4}\log_2 3 < H_{\mathrm{w}}=1\), \(H_{\mathrm{w}}-H_{\mathrm{u}} \approx +0.1887\)).
- Added Table 1 comparing all four benchmark cyclic regimes (`01 10 01 10`, `01 01 01 01`, `00 01 11 10`, `0 1`).
- Expanded Section 7 into a five-point structural analysis and Table 5 distinguishing the idealized cyclic reset mechanism from real language data (unit/alphabet granularity, unobservable cross-word pairs in 7/17 frequency dictionaries, absence of a noiseless acoustic boundary flag, first-order truncation and finite-sample plug-in bias, and separation between mean-rate shifts and cross-language dispersion).
- Added Section 8 (`Open questions`) before `Acknowledgements`, recording the three remaining empirical and verification questions (spoken-stream estimation of $L_{\mathrm{onset}}$ and $G_{\mathrm{bnd}}$, reconciliation of the 2,288 vs. 2,265 observation counts, and unified online `--udhr-zip` plus Lean 4 replay).
- Added standalone verifier `verification/verify_boundary_reset_limits.py` covering all four cyclic benchmarks, an exhaustive 336-cycle two-letter-word check, and empirical corpus-limit counts.
- Standardized control wording in `verification/verify_lingua_ir.py`, removed duplicated replay lines in `README.md`, aligned author/keyword/URL metadata across `paper/main.tex`, `CITATION.cff`, and `README.md`, and recorded offline Python verification scope transparently in `RUN_RECORD.md` and Appendix A.
- Preserved `inputs/InfoRateData.csv`, `inputs/PRESEAL.md`, `inputs/PRESEAL.sha256`, and `verification/LinguaInfoRateSymmetry.lean` byte-identical from `1.0.1`.

## 1.0.1 (2026-12-09)

- Corrected the positive-covariance contraction witness and aligned `paper/main.tex`, `verification/LinguaInfoRateSymmetry.lean`, and `certificates/lingua_ir_proof.md`.
- Published on Zenodo as `doi:10.5281/zenodo.24981051`.

## 1.0.0 (2026-12-02)

- Initial public release with Lean 4 formalization, Python replay, and UDHR character-level decomposition.
