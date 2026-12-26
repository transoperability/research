# Changelog

## 1.0.1 — 2026-12-25
- Scoped twin repunit tower ($31 \le m \le 39$) exactness claims in the Abstract, §3, and Table 2 caption as conditional on the omitted higher-order shift terms vanishing modulo $3^{51}$; added $v_3(B^3 e_3) \ge 54$, direct $q_b \in \{1,2,3\}$ factorial checks, and direct $N=368$ base-block checks in the verifier.
- Added the explicit quartic Hensel factorization system and full definitions of $S_k$, $T_k$, $A(\sigma)$, and $Q(\sigma)$ in §2.
- Removed the erroneous "(independent of $k$)" parenthetical from the Abstract and §2.
- Implemented reproducible CLI controls in the verifier (`--mutate {1,2,3}`, `--negative` exiting `1`; invalid arguments exiting `2`).
- Added $3$-adic integrality and $27 \mid T_k$ justification to the proof of Theorem 1, and noted in Verification that $0/120$ is an internal self-consistency check.
- Narrowed Rosen (2013) attribution scope, added Legendre's formula next to Stanley (1999), unified tower table headers as $y_{k_1}, y_{k_2}$, explained the plateau endpoint $3^{53}$ in the Abstract, and updated `pdfkeywords` and author-block URLs.

## 1.0.0 — 2026-12-20
- Initial exact modulo $3^{51}$ hexadecic activation opening the plateau $3^{51}$–$3^{53}$.
- Verified $0/120$ hexadecic mismatches, $29/120$ pentadecic-only mismatches (first at $k=32$, all $v_3=47$, split $(15,0,14)$ with zero mismatches at $k \equiv 1 \pmod 3$), and $27$ nonzero terms of $Q_3^{16} \bmod 3$ (max shift $64$, balanced $(9,9,9)$).
- Certified block size $B = 3^{11}$ modulo $3^{53}$; evaluated base block $k \in \{366,367,368\}$ and twin repunit tower $31 \le m \le 39$.
- Passed $69/69$ pure-stdlib dual-mode checks and $3/3$ single-mutation tests (`rc=1`).

## 1.0.0 (formatting & precision notation revision)
- Added mandatory author-block URLs (`https://www.transoperability.com/` and `https://www.transoperability.org/`) on page 1.
- Moved standalone `Open Questions` above `Acknowledgments` and `AI Disclosure` on page 4.
- Clarified Open Question 3 residue notation from `u_9(c_16) = 1` to `u_3(c_16) = 1` to match the single trit resolved at defect modulus `3^48`.
- Recompiled PDF (2x pdflatex, 0 warnings/errors/Overfull/Underfull). Mathematical results, tables, figure, and verifier unchanged.
