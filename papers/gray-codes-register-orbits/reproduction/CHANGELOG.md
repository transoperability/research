# Changelog

## 1.0.2 — 2026-12-15
- Added Proposition 4 establishing the exact full-orbit count and short-period vertex/eligible-arc decomposition at half-length `m=21` (`11` short-period classes with `49,929`, `149,796`, and `349,504` arcs per side) and the nonsquarefree parity obstruction at `m=25` (`r_full(25) = 11,258,999,068,416 = 0 mod 4`).
- Added pure-integer verifier `verification/verify_stgc_m21_and_parity_20261213.py` (extending the Möbius mod-4 check to all odd `m` in `3..199`) and cleaned `verification/verify_stgc_20261201.py` (`divmod` integer-only, `baseline` labels, AST `0/0/0/0`, dual-mode `-I -B` vs `-I -B -O` 0-byte diff).
- Updated `paper/main.tex` to Paper Style v1.7.1 (`url` with `hyphens`, `transoperability.com`/`.org`, PDF metadata, visible `Keywords:` line, 0 errors/warnings/overfulls).

## 1.0.1 — 2026-12-09
- Updated the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, witnesses, verifier and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-02
- First public release.
