# Run record — version 1.0.2, 13 December 2026

Clean-room replay of `gaia-laminar-fault-test-cover-1.0.2.zip` in a fresh temporary directory.

| Step | Result | Scope | Last line |
| --- | --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | All 10 distributed files | 10/10 OK |
| `python3 -I -B verification/verify_capacitated_star.py` | PASS | `n=2..5, D=1..6` (1,676 vectors, 806 trunk checks) | `CAPACITATED_STAR_PASS total_vectors=1676 feasible=413 infeasible=1263 joint_trunk_checks=806 ex_1_4_4_D4=7` |
| `python3 -I -B -O verification/verify_capacitated_star.py` | PASS | Dual-mode parity (`DIFF_EXIT=0`) | `CAPACITATED_STAR_PASS total_vectors=1676 feasible=413 infeasible=1263 joint_trunk_checks=806 ex_1_4_4_D4=7` |
| `pdflatex` (2 passes) | PASS | `paper/main.tex` | `0 warnings, 15 pages` |

Archived `v1.0.0` / `v1.0.1` baseline checks (`LaminarFaultTestCover.lean` in Lean 4.35.0 and `verify_gaia_laminar_v1.py --all` with NumPy/SciPy/HiGHS) were not re-executed in this revision sandbox and retain their original `v1.0.1` scope.
