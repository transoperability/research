# Changelog

## 1.0.0 (21 December 2026)
- Established the exact two-point merger variance ceiling `v_2pt(d;M) = M^2 d / (2M - d)` and proved `d^2 < v_2pt < Md` for all `0 < d < M`.
- Proved the shared evaluation identity `Q_max(v/M) = Q_cross(v/M) = -((M^2 + v)(2M - d)/M^2)(v_2pt - v)` partitioning the full `(d, v)` fiber strip into sub-ceiling feasible interior, exact coalescence locus, and super-ceiling infeasible region.
- Derived exact linear anchor thresholds at `a = M/2` and `a = M/3` and coalescence ratio markers `d/M = 1/2` and `d/M = 2/3`.
- Added Open Question remark extending the symmetric `[-M, M]` formulation to asymmetric supports `[-L, M]`.
- Added pure stdlib exact rational verifier (`verify_kurt_exact_fiber.py`) and vector Figure 1 generator (`raw/make_fig1.py`).
