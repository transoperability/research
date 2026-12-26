# Changelog

## 1.0.1 — 2026-12-22

- Previous version: `10.5281/zenodo.25523928` (1.0.0).
- Post-release review corrections:
  - Abstract, Section 1, Section 5, and Open Questions: clarified that `f` denotes the total queue length being split, not the block size in Kim et al. (where Open-Sora Plan Table 4 has block size `17`, `n = 4`, and divisible queue length `68 = 4 x 17`). Updated Open Questions comparisons to lengths `64`, `66`, and `68` at `n = 4`.
  - Section 5 and Open Questions (`Settled`): corrected the first `n = 4` tail-dumping violation from `f = 18` to `f = 6` (split `(1,1,1,3)`, ratio `4/35 > 1/16`), added the exact identity `D_tail = (n-1)[nq(3r^2-n-1)+(n+1)r(r^2-1)]`, and listed `f = 14` (`32/455 > 1/16`) alongside `f = 18, 19`.
  - Section 1 (`Explicit scope and attribution`): softened the universal claim to "balanced partitions need not be optimal on strictly convex schedules."
  - Section 7 and `verify_queue_partition.py`: added checks for the point-sum SSE formula and forward differences (`40/40`) and the exact tail-dumping discriminant (`814/814`, plus `f = 6, 14` witnesses), raising the check count to `23/23`. Explicitly noted that the script checks finite ranges while the general results rest on the analytic proofs.

## 1.0.0 — 2026-12-22

- Initial release analyzing non-divisible contiguous partitions of a linear noise queue (`f = qn + r`).
- Proved Robin-Hood transfer optimality of balanced partitions, the closed-form optimal SSE and sharp `1/n^2` boundary (`n = 2` odd equality `1/4`, `n >= 3` strict inequality `< 1/n^2`), tail-dumping failure witnesses (`f = 18, 19, n = 4`), linear-schedule `l_infinity` boundary (`= 1/n` iff `r = 1`), and convex-schedule counterexample (`sigma_k = k^2`, `f = 8, n = 2`).
- Included pure-stdlib exact rational verifier (`21/21` checks, 3 mutation negative controls) and dual-panel figure.
