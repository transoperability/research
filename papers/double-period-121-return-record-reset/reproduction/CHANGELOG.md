# Changelog

## Version 1.0.6 — 2026-12-25

Revision addressing post-release review of v1.0.5 (`doi:10.5281/zenodo.25617099`):

- **Author block, PDF metadata, and DOI wording**: Added `https://www.transoperability.org/` to the Page 1 author block in `main.tex` (verified in rendered PDF text); removed organization/program keywords from `pdfkeywords` in `main.tex` (verified via `pdfinfo`); bumped package metadata to Version 1.0.6 (referencing v1.0.5 `doi:10.5281/zenodo.25617099` as previous version); removed provisional-DOI wording for the live v1.0.5 DOI in `README.md`. Corrected the v1.0.4 and v1.0.5 changelog lines below so they do not claim these `main.tex` edits occurred prior to v1.0.6.
- **Sign-evaluation accounting and Check 1–5 token list (Section 4, README)**: Replaced the misstated `"2,927 interior integers"` phrasing with the exact breakdown (`1,870` reset-window points, `1,569` strict interior points, `2,927` total sign evaluations in Check 1); marked the five-check list in Section 4 as expected tokens on completion (Checks 3–5 executed in this version); added `reset_exhaustive=True` to the Check 1 token entry; fixed `L_pre[142:151]` to `L_pre[141:151]`.
- **Citation scope and companion titles (Section 1, bibliography)**: Removed the out-of-scope `comp25496656` citation from the `o <= 141, m <= 3326` sentence (since `25496656` covers `o <= 72, m <= 1657`) and updated `comp25463835` and `comp25496656` to their actual Zenodo titles. Cited `knuth1997` and `graham1994` in Section 4 for binomial-coefficient recurrences and finite differences.
- **Claim alignment with execution status (Abstract, Section 1, Theorem 1, Section 4, Open Questions)**: Aligned contiguity and `"certified/settled"` phrasing with the pending full Check 1–2 re-execution state, separating verified table arithmetic/patterns (Checks 3–5) from the pending exhaustive reset-window sweep; distinguished three-point pre-jump probes from the exhaustive reset-window scan in the Abstract; added a brief index-offset note for Block 27–28 durations vs. `L_res` in Theorem 2.
- **Bundled plotting script and `CITATION.cff`**: Added `make_fig1.py` regenerating `fig1_h162.png` directly from `TRANSITIONS` in `verify_h162.py` with plot label `"27 (max, o<=151)"`; aligned `CITATION.cff` (`version: "1.0.6"`, `url` listing `.org`, added `non-monotone pre-jump window` keyword). Annotated full-run commands in `README.md` with expected runtime and pending status.

## Version 1.0.5 — 2026-12-25

Revision addressing post-release review of v1.0.4 (`doi:10.5281/zenodo.25606164`):

- **Accurate execution claim (Abstract, Section 4, README)**: Narrowed the Abstract execution claim from `"All checks pass 5/5"` to the exact executed scope (`Checks 3-5 pass 3/3` in dual-mode `--tail-only` plus `--negative` exit `1`), removed `"carries forward from prior v1.0.3 verification"` from Section 4 and `README.md`, and matched the exact output token `SUMMARY: 3/3 checks PASSED (tail-only)`.
- **Exhaustive reset-window scope alignment (Section 1, Theorem 1)**: Updated Section 1 and Theorem 1 to match `verify_h162.py` Check 1's exhaustive interior scan of all 151 reset windows (`c_min..c_max`), while keeping pre-jump interiors explicitly documented as three-point probes.
- **Metadata, citations, and typography**: Updated Page 1 previous-version line and Acknowledgments to cite confirmed v1.0.4 DOI `10.5281/zenodo.25606164`; replaced the generic `comp25464255` description with its exact Zenodo title; added a one-sentence derivation of `slope_tail = 2 + rho_tail` after Theorem 2; prevented en-dash ligatures on `--negative` and `--tail-only` in `main.tex`.
- **Verifier Check 5 & comment hardening**: Updated the Check 1 inline comment in `verify_h162.py` to describe the exhaustive reset-window scan and added explicit `top4 == [(138, 20), (143, 19), (112, 18), (148, 18)]` and `Lpre[141:151] == [132] + [135]*5 + [138]*3 + [137]` gates to Check 5 in both `run_all()` and `run_tail_only()`.

## Version 1.0.4 — 2026-12-24

- Upgraded Check 1 to exhaustively scan every interior integer `c_min..c_max` of all 151 reset windows; added `--negative`, `--tail-only`, and strict CLI parsing; clarified Theorem 2 boundary list counts. (The `.org` line and `pdfkeywords` cleanup in `main.tex` were actually applied in v1.0.6.)

## Version 1.0.3

- Narrowed maximality claims to `1 <= o <= 151`; added `W`, `g_c`, `f_{d,c}` definitions and Hausdorff (1921) citation.
