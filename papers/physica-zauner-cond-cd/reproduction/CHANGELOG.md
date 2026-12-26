## Version 1.0.5 (23 December 2026)

Revision following post-release review of v1.0.4 (`doi:10.5281/zenodo.25288633`):

- **Theorem 2, proof of part (1), even case ($d$ even, $t$ odd):** Corrected the algebraic identity for the $y$-coefficient of $y^6 = (d^2-4d+4)(ty+1)+(2td-4t)y+t^2$ from $d(d-4+2t)y$ to $t\,d(d-2)\,y$, and updated the divisibility line accordingly ($t(d-2)$ is even, so $2d\mid t\,d(d-2)$). The conclusion $y^6\equiv d+1\pmod{2d}$, all theorems, tables, and verifier outputs are unchanged.
- **Version history & metadata:** Updated version header to `Version 1.0.5, 23 December 2026` with labeled `Previous public version DOI: 10.5281/zenodo.25288633` (v1.0.4); v1.0.2 preserved at `10.5281/zenodo.24981015`.

# Changelog

## 1.0.4 (2026-12-15, revision of v1.0.2)
- Proved Theorem 2: universal `S_t^x` order law (`6`/`12`, `-1` omitted), `gcd(c_omega, d') = 1` injectivity, `v_2(r) = 1`, and unconditional `(C_d)` for the second even-index branch `d = t^2 + 3` (`t >= 1`).
- Extended Theorem 3: proved unconditional `(C_d)` for all odd-`r` dimensions, including all `d >= 4` with `d == 1, 2 (mod 4)` (removing the `m^2 - 1` squarefree assumption of Theorem VI.38 for `(C_d)`).
- Extended exact division-free integer verification from `d = 350` to `d = 1,000` (`997` dimensions, `98` in `P`, `498` with `d == 1,2 (mod 4)`, `31` with `d = t^2 + 3`, `80` `S_t^x` checks).
