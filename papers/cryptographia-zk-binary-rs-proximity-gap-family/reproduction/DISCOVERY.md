# Explicit Linearized-Polynomial Proximity-Gap Counterexample Family for Binary-Field Reed–Solomon Codes

**Package ID:** `ZK_BINARY_RS_PROXIMITY_GAP_FAMILY` 
**Owner:** (v4.2`) · **Date:** 2026-12-05 KST (Erratum synced 2026-12-06 KST)

## 1. Main Theorems
Motivated by the binary-field proximity-gap barrier in FRI/STARK soundness (Dao–Kominers–Thaler–Zheng, `ECCC TR26-237`, Oct 9, 2026) and building on DEEP-FRI Lemma 3.3 (`ePrint 2019/336`, which already covers the $q=8, \alpha\neq 0$ case), we construct and verify an elementary explicit infinite family over $\mathbb{F}_{2^m}$ where **100% of line combinations** (or $(q-1)/q$ for odd $m$) exceed correlated agreement by a factor of $2\times$ (at $d=2$) and $2.67\times$ capacity (at $d=3$). Under the rate-based Johnson threshold $\sqrt{qk}$, $d=2, q=8$ sits **at** the threshold ($4 = \sqrt{16}$), whereas $q=16,32,64$ ($d=2$) and $m=6$ ($d=3$, $8 < \sqrt{192}\approx 13.86$) lie **below** the Johnson threshold while exhibiting a $2\times$ gap over correlated agreement.

### Theorem 1 (Exact $d=2$ Infinite Family, All $m \ge 3$)
Let $q = 2^m$ ($m \ge 3$) and consider $\text{RS}_q[\mathbb{F}_q, k=2]$ (degree-$\le 1$ polynomials). Define $f(x) = x^4$ and $g(x) = x^2$. Then:
1. **Exact Correlated Agreement = $2/q$** (the trivial capacity floor $k=2$): any common agreement set $S$ with degree-$\le 1$ codewords $a_1 x + b_1, a_2 x + b_2$ satisfies $x^2 + a_2 x + b_2 = 0$, which has at most $2$ roots in $\mathbb{F}_q$.
2. **Per-$\alpha$ Line Agreement = $4/q$** for **all $q$ values of $\alpha \in \mathbb{F}_q$ when $m$ is even**, and **all $q-1$ nonzero $\alpha \in \mathbb{F}_q^*$ when $m$ is odd**:
 - *Proof:* Pick $w \in \mathbb{F}_q \setminus \{0, 1\}$ with $w^2 + w + 1 \neq 0$ (exists for all $m \ge 3$). For every $\alpha \in \mathbb{F}_q^*$, set $u = \sqrt{\alpha / (1 + w + w^2)}$ and $v = w u$ (bijective squaring in char 2). Then $V = \{0, u, v, u+v\}$ is a 2-dimensional $\mathbb{F}_2$-subspace whose vanishing polynomial is $P_V(x) = x^4 + \alpha x^2 + \beta_V x$ ($\beta_V = u^3 w(w+1)$), so the evaluation vector of $f(x) + \alpha g(x)$ agrees with the codeword $\operatorname{ev}(\beta_V x) \in \text{RS}_q[\mathbb{F}_q, 2]$ on all 4 points of $V$. At $\alpha = 0$, $x^4 + \beta x = 0$ has 4 roots iff $3 \mid (2^m - 1)$ (i.e., $m$ is even). $\square$

### Theorem 2 (Exact $d=3$ Family at $m=6$, $\text{RS}_{64}[\mathbb{F}_{64}, 3]$)
For $f(x) = x^8, g(x) = x^4$ in $\text{RS}_{64}[\mathbb{F}_{64}, 3]$ (rate $\rho = 3/64$, Johnson agreement $\sqrt{qk} = \sqrt{192} \approx 13.86$, capacity $k=3$), **all $64/64$ (`100%`)** values of $\alpha \in \mathbb{F}_{64}$ admit a degree-$\le 2$ codeword agreeing on **$8/64$** points ($2.67\times$ capacity), while correlated agreement is **exactly $4/64$** (upper-bounded by $\deg(g)=4$ and achieved on the subfield $\mathbb{F}_4 \subset \mathbb{F}_{64}$ where $x^4=x$ and $x^8=x^2$).

## 2. Verification & Scope
- `verification/verify_zk_binary_rs_proximity.py` (`/usr/bin/python3 -I -B -O`, pure integer field arithmetic, `time.time` only for timing, `0 assert`, `3 NEGCTRL` PASS): verifies Theorem 1 for $m=3,4,5,6$ (`7/8, 16/16, 31/32, 64/64`, exact correlated agreement `2`), Theorem 2 at $m=6$ (`64/64`), and 3 negative controls (odd prime field $\mathbb{F}_{17}$, non-linearized $f(x)=x^3$, non-primitive polynomial).
- **Honest Scope:** Explicit elementary constructive instantiation and finite verification of the binary-field linearized-polynomial proximity-gap failure mechanism, complementary to `ECCC TR26-237` and `ePrint 2019/336`; general tight exceptional-set bounds at/above the Johnson threshold remain open (`C3`).

STATUS: COMPLETE
