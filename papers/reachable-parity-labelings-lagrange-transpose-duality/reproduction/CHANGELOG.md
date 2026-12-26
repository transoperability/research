# Changelog

## 1.0.1 (2026-12-24)
Revisions following post-release review:
- **Greedy F_2 elimination vs. leading-minor criterion**: Replaced the overbroad LU leading-minor equivalence in Lemma 1 and the abstract with the exact greedy F_2 elimination characterization (counterexample `C = I_2`, `pi = (2,1)` noted explicitly); the classical leading-principal-minor criterion applies to the special case where pivots appear in column order `1..m`.
- **Open span law statement**: Fixed the Consequence for Conjecture 1 paragraph to state the true open span law `Phi(V(A,B)) = V(B,A)` instead of the false equivalence with `Phi`-closure of `V(A,B)` (noting the `n=5` counterexample `V(1,6)`).
- **Explicit definitions and complete proofs**: Defined `h(u)`, `w = u h(u)`, `Phi`, `V(A,B)`, and deficit `d(P)` (adding column `d` to Table 2); inserted complete hand proofs for Theorem 3 (transpose duality `J(X^T) = Phi(J(X))`, unitriangularity, and involution), Theorem 4 (`GL_m(F_2)` parity laws including the inductive pivot-pairing proof of `b(C) = 1 or even`), and Theorem 6 (alien-label-free class order).
- **Prerequisites and metadata**: Added Conjecture 1 and diagonal-class (`A = B`) factor-1 prerequisites to Remark 2; fixed the duplicate `.com` URL to `.com · .org`; added Acknowledgments; updated Steingrimsson status (`n <= 14` verification and announced companion paper) and Hawkes arXiv versions (`v4`, `v2`); unified Lean 4 scope disclosure between `README.md` and Table 3 (`lean` binary absent in sandbox).

## 1.0.0 (2026-12-24)
- Initial release accompanying the exact Q1 counts for n <= 7, Lagrange transpose duality, GL_m(F_2) parity laws, class-level alien-label-free orders, and the explicit n = 5 non-locality witness for (n, d, J(P)).
- Dual-mode pure-Python and C99 verifiers match byte-for-byte (`TOTAL_FNV1A_64=bb110d558bcf344c`); independent enumerator extends checks through n = 7.
