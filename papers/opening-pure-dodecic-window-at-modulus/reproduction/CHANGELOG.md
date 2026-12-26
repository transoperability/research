# Changelog

## 1.0.1 — 2026-12-22
- Post-release review fix: corrected the unit-residue statement for $c_{12}$ in Abstract, Theorem 1, and Open Question 1. Only $u_3 = 1$ holds modulo $3^{34}$; the exact unit $-C_{11}/2^{11}$ satisfies $u_9 = 4$ ($\equiv 4 \pmod{9}$) and $u_{27} = 22$ ($\equiv 22 \pmod{27}$), so at $3^{38}$ the weight resolves to $c_{12} \equiv 4 \cdot 3^{33} \pmod{3^{35}}$.
- Softened the prose describing the computed $23/23/23$ residue-class equipartition on $0 \le k < 120$ to match the finite check.
- Updated Rosen (2013) bibliographic title and page range (IJNT 9(8), 2033--2052) and header version metadata (1.0.1, previous version DOI 10.5281/zenodo.25436302).
- The verifier script `verify_mod450283905890997363_dodecic.py` and figure `fig_dodecic_3p37.pdf` are unchanged from 1.0.0.

## 1.0.0 — 2026-12-20
- Opened the pure-dodecic 3-adic window ($3^{37}$--$3^{39}$) at modulus $3^{37} = 450{,}283{,}905{,}890{,}997{,}363$ (delta $3^{34} = 16{,}677{,}181{,}699{,}666{,}569$).
- Certified the dodecic truncation through $m = 12$ ($c_{12} = 5{,}559{,}060{,}566{,}555{,}523 \equiv 1 \cdot 3^{33} \pmod{3^{34}}$, $u_3 = 1$) with $0/120$ mismatches on $0 \le k < 120$.
- Documented the $69/120$ undecic-only mismatches starting with contiguous block $[24, \dots, 38]$ and exact $23/23/23$ three-way equipartition across residue classes modulo $3$.
- Established the Frobenius factorization $Q_3(\sigma)^{12} \equiv Q_3(\sigma)^9 Q_3(\sigma)^3 \pmod{3}$ ($9$ nonzero terms, shifts divisible by $3$, $\max\mathrm{shift} = 48$).
- Extended the $B = 3^{10}$ Wolstenholme balance modulo $3^{37}$ (direct cross-check modulo $3^{39}$), base block $m = 122$, and twin repunit re-convergence at $m = 24$ ($2 \cdot 3^{36}$), completing $(2,1,2,1,2,1,2)\cdot 3^{h-1}$ across $h = 31$--$37$.
