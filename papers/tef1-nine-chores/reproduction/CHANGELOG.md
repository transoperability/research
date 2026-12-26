# Changelog

## 1.0.2 — 2026-12-14
- Updated the verifier to keep checks active under Python optimization. The archive includes the solver inputs directly, without a duplicate nested archive.
- Added a replay with Z3 5.3.3.0. The historical transcript uses normalized output labels.
- Quantified the exact optimal approximation factor for Teh's Table 3 matrix $C_{\mathrm{T}}$ in Proposition 2 (`alpha*(C_T) = 11/10`, `4,374/19,683` finite-factor allocations, 3 attaining sequences including `(2,1,3,1,3,2,1,1,3)`), with independent pure-rational verification in `verification/verify_table3_alpha.py`.
- Distinguished the fixed-matrix gap (`11/10`) from instance-wide unboundedness at nine chores, while preserving the archived Z3 `QF_LRA` lower-bound evidence scope through `m=8`.
- Updated affiliation/keyword/homepage metadata and factual AI disclosure.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
