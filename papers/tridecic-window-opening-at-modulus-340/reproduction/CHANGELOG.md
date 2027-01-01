# Changelog

## 1.0.1 (2026-12-31)
- Following post-release review, added self-contained Notation and Definitions in Section 1 defining $c_0$--$c_3$, the recurrence for $r_0, p_0, P, R, \rho, S(\sigma)$, $T_k$, $A(\sigma)$, $y(\sigma)$, $Q(\sigma)$, $q_k \bmod 3^{37}$, $Q_3(\sigma)$, $\gamma_k$, $D_k$, $t_m(k)$, $P_B, S_1, S_2, e_2$, $u_{27}$, $d_{39}$, and the modulus-lift increment $3^{37}$.
- Corrected the false rational equality $c_{13} = 1 \cdot 3^{36}$ to $c_{13} = 3^{36}\cdot 52003/1024 \equiv 150{,}094{,}635{,}296{,}999{,}121 = 3^{36} \pmod{3^{37}}$ across the abstract, introduction, theorem, and changelog; added explicit $\pmod{3^{40}}$ notation to the twin repunit congruence at $m = 27$.
- Reframed the twin repunit tower proposition and base-block $m = 122$ outputs as computational observations produced by the truncated evaluator (sanity-checked at $k = 58, 80, 119$).
- Scoped the alternating sequence and prior symmetry statements strictly to what this self-contained record computes ($h = 40$ digit $1$ at $m = 27$).
- Added the two-line Frobenius tiling proof for $Q_3(\sigma)^{13} \bmod 3$ over $[26, 52]$.
- Removed the unrelated finite-mixture citation and explicitly distinguished Rosen (2013) (prime moduli $p$) from the present unit sums modulo $3^n$.
- Updated the bundled verifier to support `--negative` (mutating $T_{35}$ by $+1$, exit code $1$), reject unknown arguments (exit code $2$), and run extended checks for $0 \le k < 900$ ($168/900$ split $108/0/60$, $27 \mid T_k$) and moduli $3^{41}$ ($66/120$ split $31/14/21$) and $3^{42}$ ($85/120$ split $31/25/29$); updated Open Question 1 accordingly.
- Kept ASCII plain-text `3^40` and `Q_3^13` in PDF metadata and `CITATION.cff`; aligned author signature and cover date to house style.

## 1.0.0 (2026-12-20)
- Initial release opening the pure-tridecic 3-adic window ($3^{40}$--$3^{42}$) at modulus $3^{40} = 12,157,665,459,056,928,801$.
- Certified $c_{13} \equiv 3^{36} \pmod{3^{37}}$ ($0/120$ tridecic mismatches; $35/120$ dodecic-only mismatches split $22/0/13$).
- Certified full-density 27-term $Q_3(\sigma)^{13} \bmod 3$ ($\max\mathrm{shift} = 52$, $9/9/9$ mod 3).
- Verified $B = 3^{10}$ Wolstenholme shift mod $3^{40}$ (cross-checked mod $3^{42}$), base block $m = 122$, and twin repunit evaluation at $m = 27$.
- Pure stdlib read-only verifier: `passed=65 failed=0`, `diff_bytes=0` between normal and `-O` modes.
