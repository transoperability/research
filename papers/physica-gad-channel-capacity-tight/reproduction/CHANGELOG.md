# Changelog

## 1.0.2 — 2026-12-15
- Corrected Remark 2 in `paper/main.tex` to state that choosing $|e_P|=\max\{0,|e|-c_*\}$ minimizes $\lambda$ (and hence minimizes $\beta(\lambda)=1-h_2(\lambda)$).
- Replaced internal check-tag terminology with neutral labels (`boundary_checks`, `infeasible_checks`, `boundary_recoveries`, `eb_interior_witness`) across `paper/main.tex`, `verification/verify_gad_capacity_20261202.py`, `witnesses/gad_capacity_witnesses_20261202.json`, and `RUN_RECORD.md`.
- Re-verified dual-mode replay (`-I -B` and `-I -B -O`), recompiled `paper/main.pdf`, and updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS`.

### Earlier edits
- Added PDF document metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`), visible keywords, updated affiliation links (`b2agi.com` and `transoperability.org`), and an `xurl` fallback for line-breaking long URLs in `paper/main.tex`.
- Added a remark on coherence-split optimality for the phase-flip mixture and expanded the Appendix A.4 proof sketch into a full proof.
- Updated `verification/verify_gad_capacity_20261202.py` to evaluate error messages lazily (preventing Python 3.11+ integer-string conversion limits on large rational intermediates), added explicit `u_plus_1e6` and `l_minus_1e6` checks, removed wall-clock timing calls for deterministic output, and verified identical output under `-I -B` and `-I -B -O`.
- Updated `README.md`, `CITATION.cff`, `RUN_RECORD.md`, and `SHA256SUMS`.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-02
- First public release.
