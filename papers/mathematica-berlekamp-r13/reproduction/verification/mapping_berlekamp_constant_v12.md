# Definition Mapping: MATHEMATICA_BERLEKAMP_R13 v10 (`433 / 57^{3/2} = 1.00617984`)

STATUS: COMPLETE

## Target Problem & Exact Domain Mapping
- **Problem (`MATHEMATICA_BERLEKAMP_R13`):** Non-asymptotic universal Gale–Berlekamp / Bennett switching-network constant $C^* = \sup_{n \ge 1} G(n) / n^{3/2}$, where $G(n) = \min_{M \in \{+1,-1\}^{n \times n}} \max_{x \in \{+1,-1\}^n} \|M x\|_1 = n^2 - 2 R(n)$.
- **v10 Global Bound Proven (`Lean 4.35.0 Init` + zero-solver pure stdlib Python):**
  $$57^3 G(n)^2 \le 433^2 n^3 \quad \Longleftrightarrow \quad \frac{G(n)}{n^{3/2}} \le \frac{433}{57^{3/2}} \approx 1.0061798434 \quad \forall n \ge 1.$$
- **Cross-Reference of New Witnesses & Exact Operators:**
  - `n = 46` (`B_48 = [[H_{24}, H_{24}], [H_{24}, -H_{24}]]` from $H_{24} = P_1(23)$ deleting `{0, 24}`): Leaves `23` intact coordinate pairs with `0` singletons. Setting $p = (a+b)/2, q = (a-b)/2$ with $s = \|p\|_2^2 \in \{0,2,\dots,22\}$ WLOG even yields $v_j \equiv 0 \pmod 4$ with $\sum v_j^2 \le 96s$ on block 0 and $v_{j+24} \equiv 2 \pmod 4$ with $\sum v_{j+24}^2 \le 96(23-s)-4$ on block 1. Concave discrete maximization yields $G(46) \le 310$ ($310 / 46^{3/2} \approx 0.993631 < 1.0$).
  - `n = 109` (`T_{112} = [[H_{56}, H_{56}], [H_{56}, -H_{56}]]` with $H_{56} = H_2 \otimes P_1(\mathbb{F}_{27})$ deleting `{0, 56, 1}`): Leaves `54` pairs and `1` singleton. Exact paired-energy dynamic programming at $S \ge 1145$ ($B = 99$) yields minimum complementary $(s, 54-s)$ pair cost $= 139 > 99$, proving $G(109) \le 1143$.
  - `n = 145` (`P_2(73)` of order $148$ deleting `{0, 74, 1}`): Full-rank $145 \times 145$ $\mathbb{F}_2$ system (`rank = 145, nullity = 0`), strict odd-$n$ Parseval energy $E \le 148 \cdot 145 - 3 = 21457$, budget $= 24$ at $T = 1757$ ($a_0 = 11$, at most `3` defects, zero odd-$n$ sign ambiguity since $11 \equiv -13 \pmod 8$), and MITM over `<= 3` defects produces `0` survivors, proving $G(145) \le 1755$.
- **Lean 4 Unconditional Closure (`BerlekampConstant_v10.lean`):** Pure `Init` theorem `unified_433_57_bound` proves $57^3 G^2 \le 433^2 n^3$ across `1..22`, `23..241` (`v9` table updated with `46<=310, 109<=1143, 145<=1755` plus `dec_gub` on `232..241`), `242..664` (continuous CS $G^2 \le (n+3)n^2$), and `n >= 665` ($83 \cdot 57^3 \cdot 84 \le 83 \cdot 433^2 \cdot 83$), depending only on `[propext, Quot.sound]` (`0 sorryAx`).
