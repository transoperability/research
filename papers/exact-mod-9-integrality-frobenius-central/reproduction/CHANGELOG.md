# Changelog

## 1.0.0 (2026-12-19)
- Proved exact mod-9 polynomial identity $F(2 + \pi y + 3z, a, b, 3\sigma) \equiv 3(1 - \sigma - y^2) + 3\pi y(y^2 - (1 - \sigma) - z) \pmod{9}$ over $\mathcal{O}_3 = \mathbb{Z}_3[\sqrt{6}]$.
- Proved all-order mod-9 rational vanishing $3^k r_k^{(a)} \equiv 0 \pmod{9}$ ($k \ge 1$), strengthening $v_3(r_k^{(a)}) \ge -k + 2$.
- Proved exact mod-3 Frobenius central-binomial block-constancy law $3^k r_k^{(b)} \equiv 3^k c_k^{(b)} \equiv 3^k q_k^{(b)} \equiv -3^k a_k^{(b)} \equiv \binom{2\lfloor k/3\rfloor}{\lfloor k/3\rfloor} \pmod{3}$ for all $k \ge 0$.
- Proved exact mod-9 companion law $3 c_1^{(a)} \equiv 3 \pmod{9}$ and $3^k c_k^{(a)} \equiv 0 \pmod{9}$ ($k \ge 2$).
- Added unconditional proof of the non-zero half of the 3-adic Kummer law ($v_3(r_k^{(b)}) = v_3(c_k^{(b)}) = -k$ on base-3 digit-{0,1} blocks).
- Certified to $N = 40$ ($325/325$ exact checks, 4-way clean-room identical, 3 negative controls rejected).
