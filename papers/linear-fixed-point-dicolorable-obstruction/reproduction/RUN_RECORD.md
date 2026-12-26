# Reproducibility Run Record

- **Date**: 2026-12-16
- **Script**: `verification/verify_dicolorable_obstruction.py`
- **AST Hygiene**: `floats=0`, `asserts=0`, `divs=0`, `eval_exec_open=0`
- **Dual-Mode Replay**: `python3 -I -B` vs `python3 -I -B -O` — 0-byte diff, `ALL_CHECKS_PASSED`
- **Verified Claims**:
  1. Exhaustive $k=3$ ($n=6$) $2$-dicolored Schur-complement check: 78 full-rank halves, 222 half-rate acyclic digraphs with duplicates (96 with $d_{\min} \ge 3$), 0 with pairwise distinct rows (Theorem 2.1).
  2. Bidirected odd cycles $\overleftrightarrow{C_{2r+1}}$ ($r=2,\dots,12$): $\dim = 2$ if $3 \mid n$ else $0$, always $\le (n-1)/2$ (Corollary 2.2(c)).
  3. Sharpness families: $B^{(k)}$ ($k=3,\dots,10$, $\dim=k-1$), Fano $F^{(3)}$ ($n=7$, $[7,3,4]$, $0$ digons, $2$-regular, $2$-dicolorable), $O^{(k)}$ ($k=4,\dots,10$, $\dim=k$) (Theorem 3.1).
  4. Exhaustive Hall-matching maxima for $n=4,5,6$: $\max \dim = 0, 1, 2$ over $1, 252, 38{,}760$ triple sets (Theorem 4.1(a)).
  5. Exhaustive $[8,4,\ge 3]$ dual weight-$3$ barrier over all $6{,}435$ parity-check column sets: distribution $\{0: 555, 2: 2520, 3: 840, 4: 2520\}$, $\max A_3(C^\perp) = 4 < 8$ (Theorem 4.1(b)).
