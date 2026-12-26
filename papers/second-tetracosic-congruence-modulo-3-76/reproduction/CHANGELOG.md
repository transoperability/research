# Changelog

## 1.0.1 — 2026-12-25
- Fixed `c_24` unit statement in Theorem 1: removed erroneous `u_27 = 5` (modulus `M_D = 3^73` determines `c_24` only modulo `9` since `v_3(c_24) = 3*24 - 3 + v_3(C_23) = 71`; exact rational unit is `u_27 = 14`).
- Added explicit definitions of `Q(sigma)`, the coupled Hensel recursion for `S_k`, tower indices `k_1(m), k_2(m)`, and base block `m = 122`.
- Scoped the seven-level alternating coincidence (`u = 1, 2, 1, 2, 1, 2, 1`, `h = 70--76`) to clearly separate `m = 63` (certified here) from prior layers (`h = 70--75`, not re-certified here).
- Added `--mutate {1,2,3}` negative controls (each exits 1, `passed=83 failed=1`) and strict CLI validation (invalid args exit 2) to the verifier.
- Added verifier checks for `v_3(C_23) = 2`, exact rational `u_27(c_24) = 14`, and the `B = 3^16` exactness ceiling modulo `3^82` (`v_3 = 79`, leading digit `2`); total `passed=84 failed=0`, stdout SHA-256 `79e001224fcd2936be3466e47808fc7096ecbb6b642733669ccc92ef913a8c22`.
- Qualified modulus-truncation zeros (`T_76, T_77 = 0 mod 3^76`, tower `m = 64` as `(>= 76, 0)`), `Q_3^{24} mod 3` vs `Q_9^{24} mod 9` comparison, symmetric-in-window phrasing for `{50, 94}`, and scope of Rosen/Granville/Koblitz citations (Granville pages unified to `253--276`).
- Updated `CITATION.cff` (`type: article`, added `keywords`, version `1.0.1`), `README.md`, `RUN_RECORD.md`, and Page 1 metadata (`https://www.transoperability.org/`, removed `\nolinkurl`).

## 1.0.0 — 2026-12-21
- Certified the second level of the tetracosic window ($m = 24$) at $M_Y = 3^{76}$ ($M_D = 3^{73}$, mod $9$).
- Showed $Q_9(\sigma)^{24} \bmod 9$ fills $34/36$ gaps in a single step ($47/49$ support, only $\{50, 94\}$ remaining).
- Classified the $65/120$ tricosic truncation defects across $v_3 = 71$ ($48$, $(16, 16, 16)$) and $v_3 = 72$ ($17$, $(4, 5, 8)$).
- Recorded base block $m = 122$ repeated lift digits $(2, 0, 1)$ and twin repunit tower $m = 63$ coincidence at $1 \cdot 3^{75}$, extending $u = 1, 2, 1, 2, 1, 2, 1$ across seven levels ($h = 70\text{--}76$).
