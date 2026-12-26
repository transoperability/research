# Changelog

## 1.0.1 (2026-12-25)

- Scoped the $B = 3^{15}$ exactness statement in the Abstract, Section 3, and Table 2 to the quadratic shift defect $BS_1 - B^2 e_2 \equiv 2 \cdot 3^{74} \pmod{3^{75}}$; explicitly disclosed that an all-$q_b$ bound on omitted cubic/quartic shift terms is not proved here.
- Added explicit single-block term checks ($v_3(B^3 e_3) = 74$, $v_3(B^4 e_4) = 74$, $B^5 e_5 \equiv 0 \pmod{3^{75}}$) and direct $q_b > 0$ branch checks at $q_b = 1, 2, 3$ against full degree-$d$ shifted block evaluation.
- Added the explicit coupled quartic Hensel factorization system for $S(\sigma)$ ($S_0 = 6$), $T_k$, and $Q(\sigma) = \sum_{k \ge 2} q_k \sigma^k$ in Section 1.
- Added a full `\begin{proof}` for Theorem 1 citing $v_3(C_{23}) = 2 \implies v_3(c_{24}) = 71$, removed "independent" from the check-count description, and noted that the $0/120$ comparison is an expansion self-consistency check.
- Added strict CLI parsing (`--negative`, `--mutate {1,2,3}` exiting `1`; unknown/invalid flags exiting `2`), fixed verifier docstring ("fourth and final level"), and added untruncated `Q_81^23` and gap-cascade checks (`14 -> 5 -> 2 -> 0` interior, `17 -> 7 -> 3 -> 0` full `[46, 95]`).
- Marked row $k = 75$ in Table 1 as a modulus artifact from the $3^{k-1}$ factor, updated Table 2 row $m = 62$ from $(\infty, 0)$ to $(\ge 74, 0)$, added Table 3 for the five-level alternating pattern ($h = 70$--$74$), renamed base-block index to $b_0 = 122$, scoped citations (Granville page span `253--275`, Rosen $p \ge 5$), cleaned `pdfkeywords` and `CITATION.cff`, added `https://www.transoperability.org/`, and removed `\nolinkurl`.

## 1.0.0 (2026-12-21)

- Initial release (`doi:10.5281/zenodo.25540689`).
