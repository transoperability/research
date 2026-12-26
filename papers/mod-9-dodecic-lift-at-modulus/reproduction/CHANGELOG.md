# Changelog

## 1.0.0 — 2026-12-20
- Advanced the pure-dodecic 3-adic window ($3^{37}$--$3^{39}$) to modulus $3^{38} = 1{,}350{,}851{,}717{,}672{,}992{,}089$ (delta $3^{35} = 50{,}031{,}545{,}098{,}999{,}707$).
- Certified the dodecic truncation through $m = 12$ ($c_{12} = 22{,}236{,}242{,}266{,}222{,}092$, $v_3 = 33$, $u_9 = 4$) with $0/120$ mismatches on $0 \le k < 120$.
- Documented the $96/120$ undecic-only mismatches starting with $[24, \dots, 41]$, preserving exact $32/32/32$ three-way equipartition across both mod-$3$ ($23/23/23$) and new mod-$9$ ($9/9/9$) layers.
- Established the exact $15$-term expansion of $Q_9(\sigma)^{12} \bmod 9$ ($\max\mathrm{shift} = 48$) with six new mod-$9$ multiples of $3$ in three symmetric period-$9$ pairs.
- Extended the $B = 3^{10}$ Wolstenholme balance modulo $3^{38}$ (direct cross-check modulo $3^{40}$), base block $m = 122$ (all $d_{37} = 2$), and twin repunit re-convergence at $m = 25$ ($1 \cdot 3^{37}$), completing $(2,1,2,1,2,1,2,1)\cdot 3^{h-1}$ across $h = 31$--$38$.

## 1.0.0 (2026-12-20, bibliographic & attribution revision)
- Corrected Reference [2] title, issue, and page range to J. Rosen, *Multiple harmonic sums and Wolstenholme's theorem*, *International Journal of Number Theory* 9(8) (2013), 2033–2052 (`https://doi.org/10.1142/S1793042113500735`).
- Reframed Open Question 3 (`B S_1 - B^2 e_2 ≡ 2 * 3^{5n-1} (mod 3^{5n})`) as a computational observation verified directly for `n = 2, 3, 4` and an open problem for general `n >= 2`.
- Mathematical core and verifier unchanged (`65/65 PASS`).

## 1.0.0 (2026-12-20, layout pass)
- Moved the Open Question 3 congruence into display math to guarantee clean line breaks and zero margin overrun.

## 1.0.1 — 2026-12-21
- Corrected the causal explanation for the $23/23/23$, $9/9/9$, and $32/32/32$ undecic-only mismatch counts in Section 2: proved that the six mod-$9$ terms divisible by $3$ contribute $0 mod 9$ on the $v_3=1$ block $[78,104]$ and play no part in the balance, which arises from consecutive runs of lengths $54$, $15$, and $27$ on $\{24,\dots,119\}$.
- Corrected Section 4 Open Question 1 (which previously attributed $32/32/32$ to $3^{37}$ instead of $23/23/23$) and recorded the exact $3^{39}$ closure outcome ($32/32/32$ preserved; $Q_{27}(\sigma)^{12} mod 27$ has $23$ nonzero terms, $\max\mathrm{shift}=49$).
- Clarified the modulus exponent in the Abstract definition of $q_k$ from $3^{k-3}$ to $3^{35}$ to match Table 1, Section 2, and the verifier.
- Verifier (`verification/verify_mod1350851717672992089_dodecic.py`) unchanged byte-for-byte (`65/65 PASS`, dual-mode `0`-byte diff).
