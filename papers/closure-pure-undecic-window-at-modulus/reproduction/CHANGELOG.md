# Changelog

## 1.0.1 (2026-12-31)
Post-release review revision addressing all bibliography, definition, notation, scope, and verification findings:
- **References:** Removed the irrelevant finite-mixture citation; corrected J. Rosen (2013) to its actual title and page range (*Multiple harmonic sums and Wolstenholme's theorem*, IJNT 9(8), 2033--2052); explicitly retracted attributing the $p=3$ balance congruence $B S_1 - B^2 e_2 \equiv 2\cdot 3^{5n-1} \pmod{3^{5n}}$ to Rosen (2013) and labeled it as an unproved empirical observation verified at $n=2,3,4$.
- **Self-contained definitions:** Added explicit definitions of the Hensel recurrence polynomials ($c_0, c_1, c_2, c_3$), $S(\sigma)$, $T_k$ (and $27 \mid T_k$), $q_k$, $Q(\sigma)$, the four-point reduction $Q_{27}(\sigma) = 10\sigma^2 + 20\sigma^3 + 20\sigma^4 + 24\sigma^5$, $y_k$, $\gamma_k$, $D_k$, $t_m(k)$, $P_B$, $S_1$, $S_2$, $e_2$, $u_{27}$, $d_{35}$, base block $m=122$, and twin branch offsets $12{,}395$ and $71{,}444$.
- **Notation fixes:** Changed $c_{11} = 5{,}353{,}169{,}434{,}460{,}874$ to congruence modulo $3^{33}$ and corrected $q_k$ modulus from $3^{k-3}$ to $3^{33}$. Kept plain-text `3^36` and `Q_27^11` in PDF/CFF metadata titles.
- **Scope honesty:** Qualified base-block and twin repunit tower values as outputs of the bundled evaluator `eval_yk_fast`, documented exact truncation safety of $q_k$ on $k=2..39$ for $m=1..11$, and limited the $(2,1,2,1,2,1)$ claim to the $h=36$ value established here.
- **Higher-precision shift 27 & horizon:** Resolved Open Question 2 by reporting exact coefficients $27 \bmod 81$, $108 \bmod 243$, and $594 \bmod 729$ ($v_3 = 3$); corrected the Open Question 3 horizon arithmetic to modulo $3^{49}$ (13 levels $3^{37}$--$3^{49}$, breaking modulo $3^{50}$).
- **Verifier (`61/61 PASS`):** Added 6 checks (4-point $Q_{27}$ support, shift-27 mod 81/243/729, $q_k$ truncation safety, harmonic balance at $n=2,3,4$) and 3 bundled single-mutation negative controls (`--negative 1|2|3`, exit code 1; invalid args exit code 2).

## 1.0.0 (2026-12-20)
Initial release.
