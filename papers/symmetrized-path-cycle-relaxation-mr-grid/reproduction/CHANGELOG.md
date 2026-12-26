# Changelog

## 1.0.0 — 2026-12-25

- Initial release proving Kurz's Remark 4.2 conjecture (arXiv:2612.39280v1) for every `m >= 3` via an explicit Catalan-type closed form.
- Established `m! * b_bar(S) in Z` for all `S`, giving a `Z/p^s Z` solution for every prime `p` and `s >= 1`.
- Stated uniqueness strictly at the level of `(j,c)`-aggregates `x_{j,c}` (fixing `j <= r-1` to `(-1)^j`) for both even and odd `m`, with exact shape-level affine dimension `sum (p(j,c) - 1)` and explicit `m = 6` trade-off example.
- Recorded exact residuals of the zero extension from `m = 2r` to `m = 2r+1` (`P(2r) = (-1)^r / C_r`, `C(2r+1) = 2(-1)^r / C_r`), clearly attributing non-existence at `m = 2r+1, D = r+1` to Kurz's Steps 4–5.
- Explicitly bounded barrier scope to the `S_m`-symmetrized path/cycle linear relaxation and noted Kurz's Theorem 3 (`m = 4`) as an example outside it.
- Renamed companion Lean 4 file to plain filename `code/kurz_2612_39280_km_barrier.lean` and regenerated `SHA256SUMS`.
