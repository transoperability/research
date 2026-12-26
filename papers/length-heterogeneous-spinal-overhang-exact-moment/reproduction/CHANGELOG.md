# Changelog

## 1.0.4 (2026-12-26)
- PDF metadata (fixes v1.0.3 discrepancy): removed organization tokens (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `pdfkeywords` in `paper/main.tex` line 14 so both TeX and PDF metadata contain only the seven topical keywords.
- Header & author links (fixes v1.0.3 discrepancy): listed all three author URLs (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`) on page 1 (`paper/main.tex` line 28), bumped version to `1.0.4`, added previous published version `v1.0.3 (10.5281/zenodo.25643818)`, and removed the own-version DOI line and non-clickable link macro from page 1, `CITATION.cff`, and `README.md`.
- Theorem 1 left-edge scope: restricted the left-edge inequality `X_k = x_{k+1} > x_{k+1} - L_{k+1}` to `1 <= k < N` in both the theorem statement (`paper/main.tex` line 55) and the closing sentence of the proof (line 59), eliminating the undefined symbol `L_{N+1}` at `k = N`.
- Complexity boundary & bibliography: cited Harks (2026, `arXiv:2612.10978`, *NP-Completeness of the Airplane Refueling Problem*) in Remark 3 (line 98), Acknowledgements (line 151), and the bibliography (line 162) to record NP-completeness of block stacking without counterbalancing.
- Uniform-margin homogeneous solution: added Remark 4 (`rem:unif-slack`, lines 101--109) proving that under a uniform stability margin `s_k >= epsilon`, the penalty coefficient `C(L) = 1 + sum_{j=2}^N L_j / S_j` satisfies `C(L) - C(L^{(k,k+1)}) = ab(b-a)/((A+a)(A+b)(A+a+b))` and is uniquely minimized in non-increasing order and uniquely maximized in non-decreasing order; updated the Open questions accordingly.
- Minor polish: noted the `3` negative controls in the abstract and clarified in the Table 1 caption that ascending/descending orderings apply to both the homogeneous and uniform-mass columns.
- Archive records: regenerated `RUN_RECORD.md` with verified live line numbers and exact `grep` checks, and refreshed `SHA256SUMS`.

## 1.0.3 (2026-12-26, Zenodo 25643818)
- Completed `GmeinerSchulz2026` with volume, issue, and page numbers (`Amer. Math. Monthly 133(6), 540--559, 2026`).
- Note (corrected in 1.0.4): the 1.0.3 changelog had prematurely declared removal of organization tokens from `pdfkeywords`, addition of all three author URLs, and removal of the own-version DOI line; those changes were actually applied in 1.0.4.

## 1.0.2 (2026-12-26, Zenodo 25641007)
- Attribution & scope: separated prior results of Hall (2005), Paterson–Zwick (2007/2009), Treeby (2018), and Gmeiner–Schulz (2026) in the abstract, introduction, Theorem 2(2), and bibliography; clarified single-wide ("spinal", no counterweights) scope and retained the two-block top-block reach counterexample (`L_1=m_1=1, L_2=m_2=2, x_1=-1/6, x_2=4/3 > D_2=7/6`).
- Proof rigor: closed the uniqueness argument in Theorem 2 (`L_2 >= ... >= L_N` and `L_1 >= L_3`, reversed for the minimizer) and added the `N=1` case to Theorem 3(1).
- General adjacent-swap remark: added the exact `(m, L)` adjacent-swap identity connecting to Gmeiner–Schulz Lemma 2 and the NP-hardness boundary.
- Verifier: added strict CLI argument guard (exit 2), constructive arbitrary-slack equilibrium verification, real left-edge stability check, general `(m, L)` swap checks, exact 6dp Table 1 assertions, and corrected the geometric sequence comment (`below 1`).
- Archive & metadata: added `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, Concept DOI `10.5281/zenodo.25637843`, PDF author/keyword metadata, and date explanation (initial draft 16 December 2026; v1.0.0 published 26 December 2026).

## 1.0.1 (2026-12-26, Zenodo 25639017)
- Clarified top-block reach scope with the two-block counterexample; added Treeby (2018) and Gmeiner–Schulz (2026) citations and completed reference [1] title.

## 1.0.0 (2026-12-26, Zenodo 25637844; initial draft 2026-12-16)
- Initial release.
