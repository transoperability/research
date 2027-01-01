# Changelog

## 1.0.1 — 2027-01-02

Following post-release review of version 1.0.0:

- Added explicit citations to Jung (2026, `doi:10.5281/zenodo.25301385`) for the exact feasible variance interval `[v_feas_min(L, d), d/2]` and Bhatia & Davis (2000, *Amer. Math. Monthly* 107, 353--357) for the classical upper bound `v <= LR`. Reframed this paper's contribution as the self-contained negative/positive-part Cauchy--Schwarz proof, the excess-floor identity `d(d-L)^2/(2L-d)`, and the 1,230-entry grid/pocket audit.
- Justified the 1,141 feasible entries using the exact feasible interval `[v_feas_min(L, d), d/2]` (since every grid entry satisfies `v <= v_2pt^R <= d/2`), and clarified that `S_L, D, B, C` are contact-guard quantities used strictly to classify third-moment envelope branches, not for feasibility.
- Noted that the 1,230 grid entries consist of 1,190 distinct `(L, d, v)` triples plus 40 repeated entries at `(L, r) = (3/5, 5/6)` where `d = R = 2/5` and `v_2pt^R = d^2 = 4/25`.
- Stated exact probabilities `(1/2, 1/2)`, `(p_L, 1 - p_L)`, `(1 - q_R, q_R)` for the three equality laws, continuity at `d = min(L, R)`, and nonemptiness `p_L + q_R = d/(2LR) <= 1` in the proof.
- Added a remark extending the proof verbatim to any compact interval `[a, b]` with `L = mu - a` and `R = b - mu`.
- Named Bhatia--Davis (`v <= LR`) alongside `v <= d/2` in Open Question 2.
- Updated `verify_mmv_feasfloor.py` with fail-closed CLI parsing (only `[]` or `["--negative"]`, exit `2` otherwise), removed a dead overwritten assignment in Check 1, and added checks for the `1,190` distinct triples and `v <= d/2` across all `1,230` entries (`PASSED=10 FAILED=0`, negative control `PASSED=7 FAILED=3`, exit `2`).
- Standardized author block (4 lines, canonical URL without trailing slash), US cover date (`January 2, 2027`), and removed the own-DOI line from the cover page (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 — 2026-12-19

- Proved the exact piecewise global variance feasibility floor `v_feas_min(L, d)` and excess-floor identity `v_feas_min - d^2 = d(d-L)^2/(2L-d)` (for `d > L`) and symmetrically for `d > R`.
- Resolved the unpinned pocket points at `(L, d) = (1/5, 4/15)` (`j = 0..6` strictly empty) and certified all `21/21` feasible left-clipped pocket points via the exact cubic dual (`Q(-L) >= 0`).
- Completed the mutually exclusive 1,230-point ledger (`1,141` feasible + `89` empty).
- Added pure exact-rational verifier `verify_mmv_feasfloor.py` (`8/8` checks passed, `DIFF_BYTES=0`, `NEG_RC=2`, zero floats, zero asserts) and two-panel vector figure `fig1_feasfloor.pdf`.
- Compiled two-page A4 manuscript with zero warnings, zero overfull/underfull boxes, and zero errors.
