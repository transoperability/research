# Changelog

## 1.0.0 — 2026-12-24
- Initial release of *Deterministic $\Theta(\sqrt{n})$ Stretch for Consistent Path Systems and Connected Topological-Minor Closure* (`consistent-path-systems-sqrt-n-stretch-1.0.0.pdf`, 6 pages, A4).
- Constructed the explicit deterministic translation-invariant consistent path system $\mathcal{P}_q$ on $K_{q^2+1}$ ($q \ge 3$) using $X = \{\pm 1, \pm q\} \subset \mathbb{Z}_{q^2+1}$ ($m = q-1$, $d = 2$), tightened Lemma 4.2 of Cizma and Linial (arXiv:2601.21982v2) by removing the $|X|$ denominator ($1/8 \to 1/2$), proved exact stretch $\Delta(\mathcal{P}_q) = (q-1)/2$, and extended by direct edges to all $n \ge 10$ to close the polylogarithmic gap in Open Problem 6.1 (bullet 1) in order.
- Proved the pigeonhole axis-length ceiling $m \le \lfloor\sqrt{n}\rfloor - 1$ for two-generator cyclic systems (bounding axis length only).
- Proved connected topological-minor closure of $\mathcal{G}_t = \bigcup_{n \ge 1} \mathcal{G}_{n,t}$ for every real $t \ge 1$ by adapting Proposition 5.1 of Cizma and Linial (DCG 68, 2022) to $\alpha$-metrics via metric restriction, resolving the topological-minor half of Open Problem 6.4 while leaving minor-closure open for every $t \ge 1$.
- Bundled pure-integer Python 3 verifier (`verify_cizma_linial_2601_21982.py`), C verifier (`verify_cizma_linial_2601_21982.c`), independent exact checker (`check_independent_path_systems.py`), and supporting integer-lemma Lean 4 file (`cizma_linial_2601_21982_metric_path_systems.lean`).
