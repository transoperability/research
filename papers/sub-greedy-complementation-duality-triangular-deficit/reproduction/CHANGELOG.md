# Changelog

## 1.0.2 (2027-01-01)
- Revised following post-release review of version 1.0.1 (10.5281/zenodo.25421757).
- Corrected Campbell citation bibliography and attribution: attributed the $c$-unitary practical definition to Jung (2026) and updated Campbell to arXiv:2612.01830 [math.NT] (2026) as recent classical practical-number context.
- Added inline derivations under Table 1 for the exact values $f_1^*(q_k m_k)$ (via exact reduction and integer dynamic programming) and the upper bounds $f_\infty^*(q_k m_k) \le 2 f_1^*(m_k) + \lfloor(q_k-1)/m_k\rfloor$ (via the proof of Theorem 2(1) read at $c=\infty$).
- Added the explicit sufficiency construction for carry-over at $c \ge 3$ in Proposition 1 ($B = b+q = 2\sigma^*(m)+1 = 3\cdot 1 + 2(\sigma^*(m)-1)$).
- Tightened hypotheses and wording: set $m \ge 2$ and $\ell_c^*(n;0)=0$ in Theorem 1, $q \ge 2$ in Theorem 2, clarified that $r < m$ preserves multiplicity cap $c$ in Theorem 2(1), added Hermite's identity note in Theorem 2(2), and narrowed the Introduction scope sentence.
- Added Corollary 1 (forced-window lower bound via $L_1^*$) and extended Table 1 and deterministic verification to $k=7$ ($m_7=510510$, $q_7=1741811$, $\Delta=14$, exact $f_1^*(889211933610)=131$, $f_\infty^*\le 17$, gap $\ge 114$).
- Extended sub-greedy exact reduction checks to all coprime prime powers for $m=30$ (11 values, including $q=49=7^2$) and $m=42$ (10 values), and removed the unreferenced comment from `evidence/verify.py`.
- Synchronized version metadata across `paper/main.tex`, `README.md`, `CITATION.cff`, `CHANGELOG.md`, and `RUN_RECORD.md`.

## 1.0.1 (2026-12-16)
- Released as 1.0.1: version 1.0.0 was already published (10.5281/zenodo.25315508); this is candidate 1.0.0-rc2 under the next version number.
- Proved sub-greedy complementation duality, exact piecewise reduction on $(\sigma^*(m)/2, 1+\sigma^*(m)]$, and the triangular deficit lower bound.
- Rescued the $k=5$ primorial $m_5=2310$ ($q=6911$, $\Delta=2$, $f_1^*=36$) and extended exact separation to $k=6$ ($n=2905973070$, $f_1^*=70$).
- Proved general $c$-bounded block-adjunction upper bounds for all finite $c \ge 1$ and the carry-over threshold $c \ge \lceil(b+q)/\sigma^*(m)\rceil$.
- Verified deterministically under `python3 -I -B` and `-O` with 0-byte diff.
