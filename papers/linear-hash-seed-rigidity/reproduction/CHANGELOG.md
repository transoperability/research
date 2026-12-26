# Changelog

## 1.0.2 — 2026-12-14
- Generalized Theorem 1 from binary vector spaces to every finite field $\mathbb{F}_r$ ($r$ a prime power), using an additive character sum with $\mathbb{F}_r^\times$-scaling invariance to prove that for $n \ge 2m$ the nonzero orthogonal kernels partition $\mathbb{F}_r^n \setminus S$ for a unique $(n-m)$-dimensional hole subspace $S = Z^\perp$.
- Added Theorem 2 establishing the exact rigidity phase transition at $n = 2m$: for every prime power $r$ and every $m < n < 2m$, an explicit kernel-swap construction produces an optimal family of $r^m$ linear surjections whose zero-collision set $Z'$ has cardinality $r^m$ yet is not a linear subspace.
- Added Theorem 3 and Example 1 establishing an exact bijection (for $n \ge 2m$) between optimal linear universal hash families modulo $\mathrm{GL}_m(\mathbb{F}_r)$ and MRD codes in $\mathbb{F}_r^{(n-m)\times m}$ of minimum rank distance $m$, and exhibiting an explicit non-additive optimal family of nine maps over $\mathbb{F}_3^4 \to \mathbb{F}_3^2$ from the Hall nearfield $\{0\} \cup Q_8$.
- Preserved `verification/verify.py` byte-identical to version 1.0.1 and added `verification/verify_general_field_and_mrd.py` (exact integer arithmetic, `-I -B` and `-I -B -O` identical).

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-05
- First public release.
