# Changelog

## 1.0.3 — 2026-12-14
- Tightened the scope of Proposition 1 (`prop:skew`) in the abstract, statement, proof, and README to positive integers `k >= 1` (where `k^2 < k^2 + 1 < (k + 1)^2` yields `M_1 = k` and `6k + 2` nonzero box points) and added the unskewed boundary `k = 0` (`B_0 = I_2`, half-widths `(1, 1)`, `3^2 - 1 = 8` nonzero box points, `4` nonzero ellipsoid points) as an explicit example and Table 1 row.
- Added an independent `k = 0` boundary predicate (`Check 3`: `Delta = 1`, `lims = [1, 1]`, `box_nz = 8`, `ell = 4`, exact tie agreement) to `verification/check_lattice_box.py` (`checks = 13`, `fails = 0`) and updated `RUN_RECORD.md`.
- Aligned header/portal links to `https://www.transoperability.com/` and `https://www.transoperability.org/`, separated Concept DOI (`10.5281/zenodo.24881204`) and Prior published version v1.0.2 DOI (`10.5281/zenodo.24984414`),.

- Proved dual-ray equality and the division-free integer cofactor bound `Delta * z_j^2 <= R * C_{jj}` (Theorem 1).
- Proved unimodular non-invariance on the unimodular family `B_k` of `Z^2` (Proposition 1) and the fraction-free Bareiss-Fincke-Pohst residual recurrence `d_k E_{k-1} = d_{k-1} E_k - S_k(z)^2` with adjugate Schur-complement integrality (Theorem 2).
- Added exact pure-integer benchmarks across `A_2`, `A_3`, `A_4`, `D_4`, unimodularly skewed `D_4` (`944` box vs `24` ellipsoid), and `E_8` (`30,405,374` box vs `240` ellipsoid, certifying kissing number `240`).

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-07
- Lists both signs of each shortest vector. States the Python requirement and reports the computed size of the tie set.
