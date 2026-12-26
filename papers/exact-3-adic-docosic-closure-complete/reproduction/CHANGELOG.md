# Changelog

## 1.0.1 — 2026-12-24
- Added explicit monic quartic polynomial $F(x;\sigma)$, Hensel factorization $(x^2+p_0 x+r_0)(x^2-Px+R)$, uniqueness via $R(0)=4$ and $2\rho(0)=4$ in $\mathbb{Z}_3^\times$, explicit $T_k, q_k$ domains, and full-tail vanishing proof $v_3(T_k) \ge k-1 \ge 68$ for all $k \ge 69$.
- Scoped title and abstract to the window $0 \le k < 120$, added algebraic proof of $k \equiv 1 \pmod{3}$ annihilation in the leading mod-3 residual via $\gamma(\sigma)^{-43} \equiv (1+2\sigma)(1+2\sigma^9)^{-5/2} \pmod{3}$, and noted nonzero residual terms at $k = 125, 131, 134$ (all $\equiv 2 \pmod{3}$).
- Added exact sub-block ($b = 3^7$, degree $10$) $B = 3^{14}$ ceiling checks modulo $3^{72}$: $B S_1 - B^2 e_2 \equiv 11 \cdot 3^{69} \pmod{3^{72}}$ and $P_B^{\mathrm{direct}} - P_B^{\mathrm{quad}} \equiv 2 \cdot 3^{70} \pmod{3^{72}}$; unified $h = 68, 69$ exactness and $v_3(2k-1)$ working precision.
- Removed `math` import from verifier (pure `fractions`, `sys`), added partial progress tokens, `--skip-b`, `--negative`, and `--mutate {1,2,3}` fail-fast checks ($72/72$ passing).
- Scoped Rosen (2013) to $p \ge 5$ background motivation, removed uncited Knuth/Stanley entries, added companion Zenodo citations ($3^{60}, 3^{62}, 3^{64}$), upgraded Open Questions to 4-part structure, added `c_22` units $(u_3, u_9, u_{27}) = (1, 7, 16)$, sanitized relative output path in `paper/generate_fig.py`, and updated Page 1 metadata.

## 1.0.0 — 2026-12-21
- Initial release opening the docosic window ($m = 22$) modulo $3^{68}$.
