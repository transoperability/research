## 1.0.6 — 2026-12-15
- Added Proposition `prop:two-index-directional` in Section `sec:separation-6x6` (complete directional classification for two-index extensions at `n >= 6`: exact determinant reduction `det M[I u {k_1,k_2}] = -d_{21} det M_tilde[I u {k}]` and `det M^alpha[I u {k_1,k_2}] = -d_{21} det M_tilde^alpha[I u {k}]`, proving that cross-coupling `c_{.,k_1} = 0`, `r_{k_2,.} = 0`, `r_{k_1,.} != 0`, `c_{.,k_2} != 0` forces `d_{21} = 0` while leaving `d_{12}` arbitrary with all principal minors involving `k_1` or `k_2` identically zero).
- Added pure-integer dual-mode verifier `verification/verify_stone_m4_v6.py` (`checks=149 fails=0`, 8-metric AST `0/0/0/0/0/0/0/0`, verifying the 16-subset reduction identity, exhaustive `d_{21} in {-1, +1}` exclusion across all `4 x 80 x 80` signed pairs, and positive/negative controls).

## 1.0.5-rc1 — 2026-12-15
- Added Section `sec:separation-6x6` with Proposition `prop:minimal-order-sep` (`44 -> 8` under `4x4` alone vs. `44 -> 28` under `1x1 + 5x5` alone, plus explicit `5x5` separation witnesses) and Proposition `prop:two-index-schur` (two-index Schur coupling law at `n >= 6`).
- Added pure-integer dual-mode verifier `verification/verify_stone_m4_v5.py` (`checks=16 fails=0`).

## 1.0.4-rc1 — 2026-12-15
- Added Section `sec:full-minor-collapse` with Proposition `prop:schur-d0` (Schur-complement diagonal forcing `det(M) = -M^alpha_{k,k}` and `det(M^alpha) = -d`, forcing `d = M^alpha_{k,k} = 0` and `r B^{-1} c = 0`), Theorem `thm:full-minor-collapse` (exact 4x4 principal-minor formulas `det M[{i,i+1,i+2,k}] = -sigma_i sigma_{i+1} c_{i+2,k} r_{k,i}` and `det M^alpha[{i,i+1,i+2,k}] = c_{i+3,k} r_{k,i+3}`, collapsing all `44` surviving signed patterns and `164` pairs per `det(B)=-1` class to `0`, and proving `c_{.,k} = 0` for any nonzero real `r_{k,.}`), and an explicit `n >= 7` scoping remark.
- Added pure-integer dual-mode verifier `verification/verify_stone_m4_all_minors_v4.py` (`31/31 PASS`, 7-metric AST `0/0/0/0/0/0/0`).
- Removed `\hbadness=10000\vbadness=10000` from `paper/main.tex`, updated metadata/abstract/Appendix `app:verification`, and compiled `paper/main.pdf` cleanly with 0 warnings and 0 overfull hboxes.

## 1.0.3-rc1 — 2026-12-14
- Added Section `sec:3x3-collapse` with Proposition `prop:3x3-annihilation` (showing that three-by-three principal minors on `{i,i+1,k}` in `M` and `{i+2,i+3,k}` in `M^alpha` force `c_{i+1,k} r_{k,i} = 0` for all `i` in `Z_4` across every `det(B) = -1` four-cycle) and Theorem `thm:full-80-classification` (classifying all `80` nonempty signed outside rows `r_{k,.} in {-1,0,+1}^4 \ {0}`, collapsing `(62, 62, 69, 75)` survivors under `2x2` + Jacobi to a cycle-invariant `44/36` split with `0` survivors for full-support rows).
- Added pure-integer dual-mode verifier `verification/verify_stone_m4_3x3_v3.py` (`27/27 PASS`, zero floats/divisions/assertions).
- Updated `paper/main.tex` metadata (`hidelinks`), abstract, and Appendix `app:verification`, and compiled `paper/main.pdf` cleanly.

## 1.0.2-rc1 — 2026-12-14
- Added Section `sec:signed-dichotomy` with Theorem `thm:signed-generalization` (exact signed-cycle 2x2 minor sign law `-c_{i,k} r_{k,i} >= 0, sigma_i sigma_{i+1} c_{i,k} r_{k,i+2} >= 0` and full classification of all four `det(B) = -1` four-cycle classes, explaining why `k_+ = 2` opposite-positive-edges escapes every 2x2 minor sign conflict) and Proposition `prop:even-step2` (step-two vanishing for all-positive even cycles of any order `m >= 4`).
- Added pure-integer dual-mode verifier `verification/verify_stone_m4_exact_v2.py` (`28/28 PASS`, zero floats/divisions/assertions).
- Updated `paper/main.tex` metadata and compiled `paper/main.pdf` cleanly (8 pages, 0 warnings, 0 overfull hboxes). Preserved `verification/StoneM4AllN.lean` byte-for-byte from `1.0.1` (not re-executed in Python-only sandbox).

# Changelog

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-04
- First public release.
