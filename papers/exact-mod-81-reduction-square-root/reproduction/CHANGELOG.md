# Changelog

## 1.0.0 (2026-12-19)
- Proved exact mod-27 identity forcing $y^2 \equiv 1 + 14\sigma \pmod{9}$ and $w(\sigma) \equiv 2\sigma + \sigma^2 \pmod{3}$.
- Proved exact mod-81 identity $F(r, a, b, 3\sigma) \equiv 54e + 27\pi y(e - u) \pmod{81}$ in $(\mathbb{Z}/81\mathbb{Z})[\pi][y,u,\sigma]$.
- Proved all-order square-root law $y(\sigma) \equiv \sqrt{1 + \sigma/2} \pmod{27}$ and rational law $r^{(a)}(3\sigma) \equiv 2 + 18\sigma + 9\sigma^2 \pmod{81}$ ($v_3(r_k^{(a)}) \ge -k + 4$ for all $k \ge 3$).
- Proved exact Kummer carry equivalence $v_3(\binom{1/2}{k}2^{-k}) = v_3\binom{2\lfloor k/3\rfloor}{\lfloor k/3\rfloor}$ for all $k \ge 0$.
- Proved exact Kummer 3-adic law unconditionally for all $k \ge 0$ with $v_3\binom{2\lfloor k/3\rfloor}{\lfloor k/3\rfloor} \le 2$ (covering all $40/40$ indices $0 \le k \le 39$).
- Certified by `verification/verify_mod81_sqrt.py` ($627/627$ exact checks, 4-way clean-room identical, 3 negative controls rejected).
