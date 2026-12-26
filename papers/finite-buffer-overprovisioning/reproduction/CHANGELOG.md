# Changelog

## Version 1.0.0
- Initial release addressing finite-buffer overprovisioning in strategic queuing with no-regret learners (following Foster & Tardos, arXiv:2610.19179v1, and Abel et al., arXiv:2502.08898v2).
- Renamed buffer capacity from B to K to avoid collision with the minimum busy-step count B in Foster & Tardos (p. 12).
- Defined F_j once as pre-acceptance full steps (Q_j(t) = K) and counted busy steps B_j in the upper bound as in Foster & Tardos (p. 12).
- Corrected the stationary single-queue exponential upper bound by adding the missing condition lambda^(K+1) < 1/2 (explicitly recording the counterexample at K=1, lambda=9/10 where alpha_1^stat = 10 > 1.18).
- Included own-server epochs (+mu/m) in the multi-queue rotating-epoch regret bound and required mu/m + K/E < eta (hence m sufficiently large; fails at m=2).
- Corrected Table 1 at K=1 under uniform random tie-breaking to 2 (Foster & Tardos Theorem 4.9, pp. 3, 14).
- Scoped general (non-stationary) single-queue overprovisioning for K >= 2 as open between alpha_K^stat(lambda) and 1/(1-lambda).
- Documented actual scope of bundled Lean 4 source file (not executed locally; CLI absent).
