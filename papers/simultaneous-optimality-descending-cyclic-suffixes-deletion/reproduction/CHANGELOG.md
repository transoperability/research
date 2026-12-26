# Changelog

## 1.0.3 - December 2026
- New theorem: for the fixed prefixes `(01201, 10210)` the descending cyclic suffix is simultaneously optimal among all common suffixes of the same length, for all `q >= 4`, `m >= 1`, and `0 <= t <= 5 + m`.
- Comparison with the q-ary sequel of Wang, Li, and Fu (arXiv:2609.16837): for large `n` the descending pair attains the global maximum for `2 <= t <= q + 1` and falls below it for `t >= q + 2`. The question that version 1.0.2 left open is answered by that paper.
- Tie count for optimal suffixes, with the short-length exception `q = 4, m = 1`.
- New verifier `verification/verify_common_suffix_optimality.py`; explicit runtime checks in the older verifiers.
- Finite tables, ternary boundary results, and the Lean file are unchanged from 1.0.2.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1
- Archive-only revision: metadata and comment cleanup. Paper text and results unchanged.

## 1.0.0 — 2026-12-01
- First public release.
