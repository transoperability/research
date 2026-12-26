# Changelog

## Version 1.0.5 — 2026-12-25

Revision addressing post-release review of v1.0.4 (`doi:10.5281/zenodo.25606164`):

- **Accurate execution claim (Abstract, Section 4, README)**: Narrowed the Abstract execution claim from `"All checks pass 5/5"` to the exact executed scope (`Checks 3-5 pass 3/3` in dual-mode `--tail-only` plus `--negative` exit `1`), removed `"carries forward from prior v1.0.3 verification"` from Section 4 and `README.md`, and matched the exact output token `SUMMARY: 3/3 checks PASSED (tail-only)`.
- **Exhaustive reset-window scope alignment (Section 1, Theorem 1)**: Updated Section 1 and Theorem 1 to match `verify_h162.py` Check 1's exhaustive interior scan of all 151 reset windows (`c_min..c_max`), while keeping pre-jump interiors explicitly documented as three-point probes.
- **Metadata, citations, and typography**: Updated Page 1 previous-version line and Acknowledgments to cite confirmed v1.0.4 DOI `10.5281/zenodo.25606164` alongside `https://www.transoperability.org/`; replaced the generic `comp25464255` description with its exact Zenodo title; added a one-sentence derivation of `slope_tail = 2 + rho_tail` after Theorem 2; prevented en-dash ligatures on `--negative` and `--tail-only` in `main.tex`.
- **Verifier Check 5 & comment hardening**: Updated the Check 1 inline comment in `verify_h162.py` to describe the exhaustive reset-window scan and added explicit `top4 == [(138, 20), (143, 19), (112, 18), (148, 18)]` and `Lpre[141:151] == [132] + [135]*5 + [138]*3 + [137]` gates to Check 5 in both `run_all()` and `run_tail_only()`.

## Version 1.0.4 — 2026-12-24

- Upgraded Check 1 to exhaustively scan every interior integer `c_min..c_max` of all 151 reset windows; added `--negative`, `--tail-only`, and strict CLI parsing; added `https://www.transoperability.org/` and cleaned `pdfkeywords`; clarified Theorem 2 boundary list counts.

## Version 1.0.3

- Narrowed maximality claims to `1 <= o <= 151`; added `W`, `g_c`, `f_{d,c}` definitions and Hausdorff (1921) citation.
