# Changelog

## Version 1.0.1 (22 December 2026)

Revisions applied following post-release review of Version 1.0.0:

- **Lemma 2(a) equality clause:** Removed the false claim that `L(T) = L(P_n)` for `n >= 115` forces `B_1, B_2` to be paths, and added the verified `n = 115` counterexample (`B_1`: path of 55 vertices with two leaf children at its end, `B_2`: path of 57 vertices; `L(T) = 2030 = L(P_115)` while `U(T) = 73602 < 73711 = U(P_115)` and `D_29(T) = 71572 < 71681 = D_29(P_115)`). Stated strictness `D_29(T) < D_29(P_n)` via `U(T) < F_a(m) + F_{29-a}(n-1-m)` from the equality case of equation (1).
- **Theorem 3 proof:** Cited the equality case of equation (1) for the `n >= 115` strictness of Case 1.
- **Remark 4 and README:** Noted that the full exhaustive script exceeds 120 s while `verify_hta_dk29.py` runs in under 1 s.
- **Metadata and disclosures:** Updated version label to clean `Version 1.0.1` and aligned Acknowledgments and Use of AI tools text.
