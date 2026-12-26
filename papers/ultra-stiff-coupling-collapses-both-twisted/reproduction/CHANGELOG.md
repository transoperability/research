# Changelog

## 1.0.0 (2026-12-22)
- Initial release candidate resolving the ultra-stiff coupling open question (`wz_base = 100000 -> 1000000`) on `C_12` large grids `(6,4), (7,3), (7,4)` with an 11-point phase diagram across `[10000, 1000000]`.
- Certified all 20 witness modes at `wz_base = 1000000` (`untwisted`: 12 `[4,4,4]`, `half_twist`: 4 `[0,2,2]`, `point_inv`: 4 `[1,1,2]`) using pure-integer scaled `LDL^T` inertia brackets (`S = 2^100`) with Neumann/Weyl residual bounds, exact Davis-Kahan inequalities, and 3D octahedron lower-star link Morse counts `(1,3,3,1)` for both `v` and `-v`.
- Updated verifier to `pathlib.Path.joinpath` exclusively (zero `os` import, zero `/` or `//` AST nodes) and omitted `(v1.0.0)` from the PDF date header.
- Verified dual-mode replay (`python3 -I -B` and `python3 -I -B -O`) with exit 0 and 0-byte output diff.
