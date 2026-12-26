# Changelog

## 1.0.0 (2026-12-19)
- Established the final pure-sextic ($m = 6$) perturbation law for the odd-cycle Luce-mixture Laurent tower modulo $3^{21} = 10{,}460{,}353{,}203$ before the septic ($m = 7$) term activates at $3^{22}$.
- Documented single new Hensel activation $T_{21} = 6{,}973{,}568{,}802 = 2 \cdot 3^{20}$ ($v_3 = 20$), sextic constant $c_6 \equiv 8 \cdot 3^{16} \pmod{3^{18}}$, and 11-term polynomial $Q_9(\sigma)^6 \pmod{9}$.
- Lifted sextic cancellation to modulo $9$: $t_6(27r+7) \equiv t_6(81r+7) \equiv 0 \pmod{9}$ for all $1 \le r \le 100$.
- Added exact quadratic-tail correction to the $B = 3^{10} = 59{,}049$ Wolstenholme block and extended the twin repunit escalation tower through $m = 9$ ($k = 5{,}230{,}248{,}046$), establishing $m = 7$ split ($7 \cdot 3^{19}$ vs. $4 \cdot 3^{19}$), $m = 8$ re-convergence ($2 \cdot 3^{20}$), and $m = 9$ vanishing ($v_3 \ge 21$).
- Added standalone read-only pure-stdlib verifier (`verification/verify_mod10460353203_sextic.py`, 56/56 exact checks).
