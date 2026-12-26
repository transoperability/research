# Changelog

## Version 1.0.0 (December 2026)

- Initial release proving `n_min = 9` for connected unweighted coup-unstable graphs (`H_9 = C_6` with three alternating leaves; exhaustive labelled enumeration through `n = 8`, matching OEIS A001187).
- Proved exact order spectrum `{13, 15} U {n >= 17}` for coup-unstable median graphs via `Q_3`-seeded Mulder convex expansion through `n = 16` (`2` at `n = 13`, `32` at `n = 15`, `0` at `n <= 12, 14, 16`) and explicit infinite families `M_{13+2t}` and `M_{18+2t}`.
- Recorded the distance-dependent hypercube threshold remark `alpha*(d) = 1 - (floor(d/2)+1)/(2d)` crediting Wagner (1983), Fritsch and Wattenhofer (2022), and Jackson, Safi, and Sonin (2026).
- Archived reproducible exact-integer Python, C99, and arithmetic-scoped Lean 4 verification files.
