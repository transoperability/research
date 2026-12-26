# Changelog

## 1.0.3 — 2026-12-15
- Promoted the arbitrary-frame (finite and infinite) irreflexive-reduction identities (`prop:arbitrary_reductions`) and arbitrary-frame soundness & strict logic inclusions (`prop:arbitrary_soundness`) from appendix sketches to complete proofs in Section 5, including new full semantic proofs that $\mathrm{A5}_{\mathrm{nt}}$ and $\mathrm{A5}_{\mathrm{triv}}$ are valid on all $\mathbf{KB5}$ and $\mathbf{S5}$ frames.
- Added `verification/verify_n5_s5_and_bimodal_20261214.py` and Proposition 7 (`prop:n5_bimodal`), exhaustively verifying all four schemata across all $B_5 = 52$ five-world equivalence frames ($1{,}703{,}936$ frame-valuation triples) and certifying minimal $1$- and $2$-world loop-sensitivity witnesses separating $\mathcal L(\scn,\Box)$ and $\mathcal L(\scn,\Delta)$ from irreflexive reduction.
- Added a provenance clarification in `README.md` distinguishing the legacy shorthand in archived `inputs/REPORT.md` from the current `RUN_RECORD.md` output naming.

### Earlier edits
- Added Proposition 4 (`prop:minimality`) and standalone verifier `verification/verify_minimality_and_eucl_20261213.py`, establishing the full $4 \times 4$ schema validity matrix at $n=4$ (including $\mathrm{A5}_{\mathrm{eucl}}$ on all $185$ Euclidean reductions $(\mathbf{K5}_4)^{-T}$, all $89$ $(\mathbf{K45}_4)^{-T}$, and all $355$ $(\mathbf{K4}_4)^{-T}$) and proving exact world-count minimality $(5,4,4,3,3)$ for all five countermodels in Table 2.
- Replaced `pathlib` `/` path joining in `verification/verify_strong_contingency_20261202.py` with `os.path.join` so both Python scripts have integer-only ASTs (`floats=0 asserts=0 divs=0 eval_exec=0`).
- Updated `paper/main.tex` metadata, homepages, `Keywords` line, and `url` package configuration (`pdflatex` clean compile, 10 pages, 0 errors, 0 overfulls).

## 1.0.2 — 2026-12-09
- Rewrote the opening and expanded explanations, acknowledgements, and references.

## 1.0.0 — 2026-12-02
- First public release.
