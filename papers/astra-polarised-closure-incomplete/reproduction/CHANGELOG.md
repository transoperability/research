# Changelog

## 1.0.4 — 2026-12-25
- Patched `verification/verify_astra_closure_v1.py` line 115 to call `.convert_to(sp.QQ).rank()` before ranking integer `DomainMatrix` instances (fixing `DMNotAField: Not a field` on SymPy 1.12); recorded Python, NumPy, and SymPy versions in `RUN_RECORD.md`.
- Relabelled Proposition 2 (`prop:stab-class`) as a proposed stabilizer classification by cycle parity and aligned the Appendix accordingly (noting that no later statement depends on the general classification).
- Corrected Proposition 2 item 2 so the compact `U(1) x U(1)` vs. non-compact `C^*` split is stated in terms of reality of the eigenvalues of `K = H_- H_+^{-1}` (rather than definiteness of `H_+`), noting the open indefinite-`H_+` real-eigenvalue regime and adding the brief proof of the spectral split.
- Added the brief two-odd-walk spanning argument in Proposition 2 item 3 for non-bipartite graphs with `beta_1 >= 2`.
- Clarified in the abstract that the six-parameter closure Jacobian is taken with respect to `(R, sigma, A_1, phi_1, m_0, k_chi)` with total flux, centre, and position-angle offset held fixed.
- Added a note under the Example `ex:slices` table stating that the displayed ranks are numerical at the specified assignments and that `4*beta_1 - 2` and `2*beta_1 - 1` remain targets (Appendix).
- Aligned wording in Proposition 1 (pure-Python spanning-tree enumeration without Kirchhoff determinant), Appendix A.1 (`min_sv_margin` distinguished from rounding residuals), and `certificates/astra_closure_conditioning_proof.md` (`beta_1 >= 2` qualifier and "three selected trees").
- Removed unassigned DOIs from the title block, `README.md`, and `CITATION.cff`, referencing Concept DOI `10.5281/zenodo.24705124` and prior public version `1.0.3` (`10.5281/zenodo.25534866`).

## 1.0.3 — 2026-12-16
- Added Proposition 2 (general stabilizer classification by cycle parity and odd-unicyclic spectral split) and Proposition 3 (global uniform-EVPA `GL(2,C)` gain absorption and `k_chi -> -k_chi` parity symmetry) to `paper/main.tex`.
- Updated `verification/verify_astra_closure_v1.py` to remove the `networkx` dependency (pure-Python Kruskal MST, BFS paths, and Union-Find tree census) and enforce `-O`-immune `check()` assertions; replaced residual `NetworkX` phrasing in `paper/main.tex` with the pure-Python Kirchhoff/Kruskal implementation.
- Added `verification/verify_astra_closure_v2.py` verifying the `C_3` odd-unicyclic spectral split in exact `Q[i]` arithmetic, global `GL(2,C)` absorption (`2.67e-15`) and parity congruence (`4.74e-16`), step-size sensitivity (`eps/2, eps, 2*eps`), and full 49-dimensional visibility Jacobian row-space projector equality (`proj_diff=6.98e-08`) across Best, MaxSNR, and Worst spanning trees.
- `verification/verify_astra_closure_v2.py`: the null check of the `m0` and `k_chi` columns at the uniform point now uses step `1e-4` instead of `1e-6`. At `1e-6` the rounding error exceeded the unchanged tolerance `1e-9` on a second platform (`2.48e-09`). The same columns at unit twist were added as a control.
- Applied release metadata (`B2AGI · TRANSOPERABILITY`, 4 common keywords, `pdftitle`/`pdfauthor`, `hidelinks`, `CITATION.cff` without `date-released`, `arXiv:2108.11400v3`, `arXiv:2108.11399v3`, `arXiv:2510.12093v1`).

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
