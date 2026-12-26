# Changelog

## 1.0.0 — 2026-12-20
- Closed the pure-dodecic 3-adic window ($3^{37}$--$3^{39}$) at modulus $3^{39} = 4{,}052{,}555{,}153{,}018{,}976{,}267$ (delta $3^{36} = 150{,}094{,}635{,}296{,}999{,}121$).
- Certified the dodecic truncation through $m = 12$ ($c_{12} = 122{,}299{,}332{,}464{,}221{,}506$, $v_3 = 33$, $u_{27} = 22$) with $0/120$ mismatches on $0 \le k < 120$.
- Documented the frozen $96/120$ undecic-only mismatches starting with $[24, \dots, 43]$, with exact $32/32/32$ balance ($23$ mod-$3$ + $9$ mod-$9$ + $0$ mod-$27$ per class).
- Established the exact $23$-term expansion of $Q_{27}(\sigma)^{12} \bmod 27$ ($\max\mathrm{shift} = 49$) with $8$ multiples of $9$ and missing shifts $\{37, 41, 46\}$.
- Extended the $B = 3^{10}$ Wolstenholme balance modulo $3^{39}$ (direct cross-check modulo $3^{41}$), base block $m = 122$, and twin repunit re-convergence at $m = 26$ ($2 \cdot 3^{38}$), completing $(2,1,2,1,2,1,2,1,2)\cdot 3^{h-1}$ across $h = 31$--$39$.

## 1.0.0 (2026-12-20, bibliographic & attribution revision)
- Corrected Reference [2] title, issue, and page range to J. Rosen, *Multiple harmonic sums and Wolstenholme's theorem*, *International Journal of Number Theory* 9(8) (2013), 2033–2052 (`https://doi.org/10.1142/S1793042113500735`).
- Reframed Open Question 3 (`B S_1 - B^2 e_2 ≡ 2 * 3^{5n-1} (mod 3^{5n})`) as a computational observation verified directly for `n = 2, 3, 4` and an open problem for general `n >= 2`.
- Mathematical core and verifier unchanged (`66/66 PASS`).
