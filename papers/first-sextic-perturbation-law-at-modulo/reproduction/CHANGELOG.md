# Changelog

## 1.0.0 (2026-12-19)
- Established the first sextic ($m = 6$) perturbation law for the odd-cycle Luce-mixture Laurent tower modulo $3^{20} = 3{,}486{,}784{,}401$, documenting dual activation of $T_{18} = 1 \cdot 3^{19}$ and $T_{20} = 2 \cdot 3^{19}$ and sextic coefficient $c_6 \equiv 2 \cdot 3^{16} \pmod{3^{17}}$.
- Proved exact vanishing of $t_6(27r+7)$ and $t_6(81r+7)$ modulo $3$ for $1 \le r \le 100$, and documented the exact modulo-$243$ break of quintic cancellation ($18$ hits for $27r+7$, first at $r=2$; $12$ hits for $81r+7$, first at $r=1$).
- Extended the twin repunit escalation tower $t_m = (3^m - 1)/2$ through $m = 8$, establishing exact $v_3 = 19$ re-convergence at $t_7 = 1{,}093$ ($y_k \equiv 1 \cdot 3^{19}$) and vanishing modulo $3^{20}$ at $t_8 = 3{,}280$ ($v_3 \ge 20$).
- Added standalone read-only pure-stdlib verifier (`verification/verify_mod3486784401_sextic.py`, 57/57 exact checks).
