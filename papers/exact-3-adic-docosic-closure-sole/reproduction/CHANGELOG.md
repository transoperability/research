# Changelog

## 1.0.1 — 2026-12-24
- Added self-contained Section 1 definitions for the quartic factorization system $(c_3, c_2, c_1, c_0; P, R, p_0, r_0, \rho, S)$, coefficientwise reduction $Q_r(\sigma) := Q(\sigma) \bmod r$, unit digits $u_3, u_9$, block constants $P_0, S_1, S_2, e_2$, coefficients $y_k$, and twin repunit tower indices (explicitly noting no external provenance is claimed for the offsets $12395, 71444$).
- Narrowed Section 4 and Abstract claims from "final exact level" / "+5 scaling law confirmation" to the single computed point $r = 14$ ($B = 3^{14} = 4782969$, $B S_1 - B^2 e_2 \equiv 11 \cdot 3^{69} \pmod{3^{72}}$), clarified that Rosen (2013) treats prime-$p$ multiple harmonic sums and does not prove the general-$r$ law or threshold criterion, and marked Table 2 tower values as evaluator outputs.
- Fixed the dropped exponent in Section 3 ($6 \cdot 2^{21} \equiv 3 \pmod{9}$), added the structural explanation for degree $89$, and resolved prior Open Question 2 by certifying $Q_{27}(\sigma)^{22} \bmod 27$ ($46$ terms, $45$ units with split $(15,15,15)$, sole $v_3 = 1$ term $12\sigma^{89}$, zero $v_3 = 2$ terms).
- Explicitly stated and verified Theorem 1 prerequisites ($27 \mid T_k$, $27 \mid (y_k - \gamma_k)$, $54 q_k \equiv T_k \pmod{3^{69}}$ for $0 \le k < 120$), noted $T_{70,71} \equiv 0 \pmod{3^{69}}$ is automatic from $3^{k-1}$, and marked the $45$-term unit count in $Q_9^{22}$ as computationally verified.
- Added direct power-series verification ($N = 368$) of base-block values $y_{366}, y_{367}, y_{368} \bmod 3^{69}$ independent of the $B = 3^{14}$ evaluator.
- Upgraded verifier to `77/77` checks with `--skip-b`, `--mutate {1,2,3}` (exit `1`), and unknown-argument rejection (exit `2`); measured full runtime (`~161 s`).
- Cleaned bibliography (removed unused Knuth 1997 and Stanley 1999 entries), clarified Figure 1 caption (plots hardcoded verified residues), replaced hardcoded path in `paper/generate_fig.py` with a portable relative path, cleaned `pdfkeywords`, and formatted Open Questions into Settled / Open / Decisive step / Start here.

## 1.0.0 — 2026-12-21
- Initial release (`https://doi.org/10.5281/zenodo.25542999`, concept DOI `https://doi.org/10.5281/zenodo.25542998`).
