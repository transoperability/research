# Changelog

## 1.0.0 (2026-12-26)
- Initial release candidate resolving Conjecture 3.4 of Wenxin Jiang (`arXiv:2612.21154v1`).
- Proved exact integration-by-parts reduction (Theorem 1), quadratic Lyapunov upper-bound certificate yielding `J(r) <= 64799011/163072000 ≈ 0.397364 < 199/500 = 0.398 < 0.40` for all measurable `r:(0,1)->[0,1]` (Theorem 2), closed-form 4-regime mixed-top lower bounds `> 0.3865` and `> 0.3873` (Theorem 3), and unconditional planning rule (Corollary 4).
- Used printed numbering from `arXiv:2612.21154v1` throughout (no TeX labels), recorded the step-function search lower bound as at least `0.39295` (not certified), clarified that `≈ 0.3874` and any apparent gap are observations from one 4-regime family, documented the exact Lean 4.35.0 integer-only scope, and provided 4-part general Open Questions.
- Bundled byte-identical Python and C99 verifiers (`FNV1A_64=d0267d7ce358eed1`, `--negative 1..4` exit `1`) plus `ap_variance_certificate.lean`.
