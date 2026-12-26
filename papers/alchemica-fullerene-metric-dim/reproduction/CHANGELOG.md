# Changelog

## 1.0.4 — 2026-12-24
- Post-release review corrections to the Abstract, Introduction, and Section 7: clarified that the minimum order 40 applies to the `(3,6)` class specifically and documented the explicit 3-connected `(4,6)`-fullerene on 20 vertices (`dim = 4`, witness `{1,2,8,12}`), refuting the `(4,6)` half of the Akhter–Farooq conjecture as well.
- Added `witnesses/v20_46_spherical_faces.json` and `verification/verify_v20_46_fullerene.py` (standard-library, zero `assert`, zero `float`).
- Replaced `assert` statements in `verification/verify_v40_planar_faces.py` with explicit runtime `ValueError` checks so verification remains active under `python3 -O`.
- All `(3,6)` mathematical results (Theorem 1, Propositions 2 and 3, Tables 1 and 2), witnesses, and `verification/Fullerene40_kernel_v2.lean` are unchanged from 1.0.3.

## 1.0.3 — 2026-12-23
- Post-release review corrections to Appendices A.1 and A.5: accurately described the shipped standard-library checker `verification/verify_fullerene_metric_dim_v3.py` and its exact success line (`FULLERENE_CERT_PASS conn3_16=16 v40_exact_dim=4 conn2_v16_exact_dim=4 ob0_b2_24=23 neg_controls=2`), explicitly noting that the NetworkX 3.7 / NumPy 2.5.4 census program and the OR-Tools CP-SAT optimization program are outside the archive.
- Standardized all three replay commands in Appendix A.1 to use the `verification/` prefix from the archive root, and clarified in the docstring/comments of `verification/verify_fullerene_metric_dim_v3.py` that the minimal 2-connected counterexample checked is `G(0,2,0)` of order 12 (retaining the historical `conn2_v16` stdout field name).
- All mathematical results (Theorem 1, Proposition 2, Proposition 3, Table 1, Table 2), witnesses, and `verification/Fullerene40_kernel_v2.lean` are unchanged from 1.0.2.

## 1.0.2 — 2026-12-16
- Added the equidistant-bisector exclusion argument and `Proposition 2` (`26-pair equidistant-bisector cover`) in Section 4, together with `Table 2` in Appendix A.10, showing that the 26 pairs cover all 9,880 vertex triples of `G(1,4,0)` (starting with `(0,10)`, which alone covers 3,276 triples).
- Explicitly separated the 26-pair certificate compression from the exhaustive Lean 4 kernel proof (`Fullerene40_kernel_v2.lean`) and stated that minimality of 26 pairs is not verified here.
- Added pure-Python standard-library verifier `verification/verify_equidistant_cover_v40.py` and replaced the heavy census scripts with the fast pure-Python certificate verifier `verification/verify_fullerene_metric_dim_v3.py` (< 1s) backed by `witnesses/fullerene_witnesses.json`.
- Aligned author affiliation (`B2AGI · TRANSOPERABILITY`), project URLs, common keywords (`B2AGI, Transoperability, Theory of Transoperability, ToT`), and `Use of AI tools.` disclosure.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
