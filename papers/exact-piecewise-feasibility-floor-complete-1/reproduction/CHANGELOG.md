# Changelog

## 1.0.0 — 2026-12-19

- Proved the exact piecewise global variance feasibility floor `v_feas_min(L, d)` and excess-floor identity `v_feas_min - d^2 = d(d-L)^2/(2L-d)` (for `d > L`) and symmetrically for `d > R`.
- Resolved the unpinned pocket points at `(L, d) = (1/5, 4/15)` (`j = 0..6` strictly empty) and certified all `21/21` feasible left-clipped pocket points via the exact cubic dual (`Q(-L) >= 0`).
- Completed the mutually exclusive 1,230-point ledger (`1,141` feasible + `89` empty).
- Added pure exact-rational verifier `verify_mmv_feasfloor.py` (`8/8` checks passed, `DIFF_BYTES=0`, `NEG_RC=2`, zero floats, zero asserts) and two-panel vector figure `fig1_feasfloor.pdf`.
- Compiled two-page A4 manuscript with zero warnings, zero overfull/underfull boxes, and zero errors.
