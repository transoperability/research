# Changelog

## 1.0.2 — 2026-12-13
- Added Theorem 2 (`thm:capacitated`) and Corollary 1 (`cor:trunk-cap`) establishing the exact feasibility criterion (`c_1 + c_2 >= D`) and closed-form minimum `a + (n-1)(D-a)` (`a = min(c_1, floor(D/2))`) for heterogeneous integer-capacitated disjoint bundles and shared-trunk instances, explicitly distinguished from the arbitrary-weight general tree recurrence of Section 4.
- Added pure-integer 5-ZERO verifier `verification/verify_capacitated_star.py` confirming `1,676` sorted capacity vectors (`n=2..5`, `D=1..6`; `413` feasible, `1,263` infeasible), `806` joint-trunk checks, and the `(1,4,4)`, `D=4` witness (`7`).
- Aligned header metadata, homepages (`https://www.transoperability.com/`, `https://www.transoperability.org/`), and keywords (`B2AGI, Transoperability, Theory of Transoperability, ToT`) with `00_START_HERE`.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
