# Changelog

## 1.0.2 (verifier stdlib update) — 2026-12-18
- Replaced `numpy` and `scipy.optimize` (`linprog`, `milp`, `LinearConstraint`, `Bounds`) dependencies in `verification/verify_2_21_milp.py` and `paper/verify_2_21_milp.py` with pure Python standard-library exact arithmetic (`fractions`, plus `time` in `paper/verify_2_21_milp.py`).
- Replaced the edge-level MILP check with an exact per-clique DP matching and altruistic-donor feasibility solver (`exact_edge_check`), and replaced the parity LP relaxation call with an exact primal-dual `Fraction` LP optimality certificate over all 44 odd-clique types (`K_3`..`K_11`).
- Verified all four Python scripts pass `python3 -I -S -B` and `python3 -I -B -O` with exit code 0 and zero stderr. Refreshed `RUN_RECORD.md` and `SHA256SUMS`; `paper/main.pdf` is unchanged (`6c8bca09418680fdabf5c5aa8086a24f0b5e3bc7779f059229138136ce8d2912`).

## 1.0.2 — 2026-12-16
- Directly compared model, coalition-blocking, and altruistic-donor budget definitions against the companion sequel (`doi:10.5281/zenodo.25078998`).
- Updated Abstract, Section 1, Section 5, and Appendix A.4 to resolve the outdated "open for arbitrary $a$" phrasing: Theorem 1 of `doi:10.5281/zenodo.25078998` proves $d^*(H_a)=2a-1$ for all $a \ge 1$ and Theorem 2 proves $\lfloor 2|V|/21\rfloor$ for $S_3$-symmetric disjoint odd-clique unions, while the $a=1,\dots,4$ exhaustive enumerations here serve as an independent finite check of the general formula, distinct from the still-open asymptotic threshold for unrestricted three-organization graphs.
- Added standard author metadata (`www.transoperability.com`, `transoperability.org`), `Theory of Transoperability, ToT` keywords, factual AI disclosure, and refreshed `SHA256SUMS`.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
