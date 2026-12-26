# Changelog

## 1.0.1 (2026-12-23)
- Post-release review fix in Section 1 (Introduction): corrected the smallest order admitting an affinely inequivalent primitive pair with isomorphic nerves from $n = 16$ to $n = 8$, giving the explicit witness $A = \{0,1,2,5\}$, $B = \{0,1,3,4\}$ with vertex map $(\pi(0),\dots,\pi(7)) = (0,1,6,7,4,5,2,3)$ and confirming no such pair for $n \le 7$.
- Compatibility fix in `verification/verify_release.py`: replaced `int.bit_count()` with `bin(x).count("1")` so the verifier runs cleanly on CPython 3.9 as well as 3.10+, and added direct checks for the $n = 8$ witness and $n \le 7$ absence.
- Updated `CITATION.cff` (`type: article`, cleaned citation metadata fields), `README.md`, `RUN_RECORD.md`, and the paper metadata block (`Open Questions`, acknowledgments, and AI-use disclosure).

## 1.0.0 (2026-12-15)
- Proved bipartite-complement duality for primitive orbit covers on $\mathbb{Z}_n$ ($n \ge 3$), reducing $1 \le k \le n-1$ to $2 \le k \le \lfloor n/2 \rfloor$ (Theorem 1).
- Exhaustively classified all $4{,}427$ primitive affine classes at $n=21$ across $2 \le k \le 10$, settling all $1 \le k \le 20$ with zero affinely inequivalent nerve-isomorphic pairs (Theorem 2, Table 1).
- Identified a $k=6$ Gram-walk separation witness at $n=21$ (Proposition 3) and verified $n=16$ ($k=5,7$) and $n=15$ ($k=2..7$) controls.
