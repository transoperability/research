# Changelog

## 1.0.0 — 2026-12-25

- Initial preprint release (`Status: Preprint (Version 1.0.0)`).
- Theorem 1 establishes failure of Kahn's conjecture on Harvey's $H_4(2,2)$ array for the sparse paving matroids $P_8''$ (relaxation-minimal: 8/8 single relaxations solvable) and ternary $P_8$ (Oxley 2011, p. 651), crediting known field facts for $P_8''$.
- Corrected determinant $\det(A(b,y)) = (b-1)^2(by^2-1)$ and $\mathrm{GF}(8)$ notation ($x$).
- Theorem 2 gives the necessary divisibility condition $m \mid rc$ for $H_{2m}(r,c)$ (hand proof), closed-form sufficiency for $c=m$ ($m=2..10$), exact iff for $m=2,3$ only, and partial certificates for $m=4$ (omitting invalid transposition claim).
- Proposition 3 exhaustively verifies Kahn's conjecture for rank-$3$ arrays with two distinct bases ($487, 34, 4$ matroids $\times 512$ grids), crediting rank $\le 2$ to Dinitz/Galvin.
- Table 1 transparently labels hand proofs, exhaustive enumerations, and Lean 4 scope (`KahnPackage.lean`: `thm03_m4sp_kahn_unsolvable`).
