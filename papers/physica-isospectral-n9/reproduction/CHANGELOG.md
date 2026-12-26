# Changelog

## 1.0.3 — 2026-12-16
- Proved the structural reason why the three nine-vertex graphs share the exact scattering polynomial $(z^4-1)^5(z^4+1)$ while having distinct degree products $\det T \in \{1920, 3072, 3456\}$, generalizing to all subdivided star-multigraphs $G(r_1,\dots,r_t)$ via the rank-two shifted two-step random-walk matrix on the hubs (Proposition 1).
- Audited all 316 archived nine-vertex spectral classes in exact arithmetic (Proposition 2): 111 of 316 classes (100/305 pairs, all 10 triples, and the unique quadruple containing $G(1,5)$, $G(2,4)$, $G(3,3)$, and $G_*$ with $\det T=2304$) have unequal $\det T$, including 3 of the 59 degree-two-free pairs.
- Contrasted four edge-length and degree-two conventions (Section 4, Proposition 3, Table 1), showing that dissolving degree-two vertices breaks equilateralness on $G(2,4)$ (producing a $4\ell$ self-loop) and $G_*$, re-normalizing reduced multigraphs breaks isospectrality by total length, and lengthening a single path from $2\ell$ to $3\ell$ splits $G(1,5)$ and $G(3,3)$ into three pairwise distinct exact normalized-adjacency polynomials.
- Added standalone exact-arithmetic verifier `verification/verify_detT_and_length_assumptions.py` (standard library only, verified with `-I -B` and `-I -B -O`), added Gutkin–Smilansky (2001) and Kurasov–Nowaczyk (2005) references, and aligned metadata (`B2AGI · TRANSOPERABILITY`, institutional links, ORCID, and common keywords).
- Streamlined `verification/` to ship exclusively portable, argument-free, read-only Python verifiers (`verify_detT_and_length_assumptions.py`, `check_n9_groups_v2.py`, `replay_n9_recount_20261201.py`); legacy macOS/Accelerate C++ scan prototypes and superseded `check_n9_groups.py` remain archived in the published base v1.0.2 Zenodo record.

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-02
- Verified all archived spectral groups in exact arithmetic and reconciled every archived graph with the 644 graphs in Pistol’s checked notebook. Clarified the count in the printed table and made the replay commands portable.
