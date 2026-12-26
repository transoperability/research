# VOILÀ 2.0 — V01: Sascha Kurz (*Divisible codes*, `arXiv:2112.11763`)

- **Source:** Sascha Kurz, *Divisible codes*, `https://arxiv.org/abs/2112.11763` (`chap_div_codes_arxiv_rev.tex`, obtained via the `literature-search-arxiv` skill).
- **Frontline Scope:** Exact $\mathbb{Z}/\mathbb{Q}$ MacWilliams dual certificates and bounded integer-box infeasibility for open projective divisible code lengths (`Lemma 7.8`, `Lemma 7.4` / Research Problem, and `Lemma 7.12` source audit).

---

## 1. Theorem `V01-A`: Unconditional Impossibility of Projective $9$-Divisible Ternary Length $n = 77$

For any projective ($B_1 = B_2 = 0$) $9$-divisible $[77, k]_3$ linear code (equivalently any $3^2$-divisible set of $77$ points in $\mathrm{PG}(v-1, 3)$), the $t \in \{0, 1, 2, 3, 4\}$ MacWilliams identities parameterized by $x = 3^{k-4}$, $y = x B_3 \ge 0$, $z = x B_4 \ge 0$ obey:
$$\sum_{i=1}^{8} \binom{77 - 9i}{t} A_{9i} - 3^{4-t}\binom{77}{t} x - \mathbf{1}_{t \ge 3} 3^{4-t}\binom{74}{t-3} y - \mathbf{1}_{t \ge 4} 3^{4-t}\binom{73}{t-4} z = -\binom{77}{t}.$$

1. **Lower-dimension elimination ($k \le 8$):** Multiplier $u_1 = (368, -27, 1, 0, 0)$ yields the exact factored polynomial $P_{u_1}(9i) = \sum_{t=0}^4 u_{1,t}\binom{77-9i}{t} = \frac{81}{2}(i - 5)(i - 6) \ge 0$ for all $i \in \mathbb{Z}$ (`[810, 486, 243, 81, 0, 0, 81, 243]`), zero $y, z$ terms, and $9x \ge 1215 \implies x \ge 135 > 81 = 3^{8-4}$. At $k = 9$ ($x = 243$), $u_1$ forces $810 A_9 \le 972 \implies A_9 \le \frac{6}{5}$.
2. **Upper-dimension elimination ($k \ge 10$):** Multiplier $u_2 = (688160, -25597, -2871, 444, -18)$ yields the exact factored polynomial $P_{u_2}(9i) = \frac{243}{4}(858 - 81i)(i - 1)(i - 5)(i - 6) \ge 0$ for all $i \in \{1,\dots,8\}$ (since $858 > 81 \cdot 8$, $i \ge 1$, and $(i-5)(i-6) \ge 0$), $y_2 = 0$, $z_2 = 18 \ge 0$, and $3267 x \le 1563705 \implies x \le \frac{5265}{11} < 729 = 3^{10-4}$.
3. **Final $k = 9$ elimination:** Multiplier $u_3 = (303968, 2591, -3915, 444, -18)$ has exact factored polynomial $P_{u_3}(9i) = \frac{243}{4}(777 - 81i)(i - 2)(i - 5)(i - 6)$, which is $\ge 0$ for $i \in \{2,\dots,8\}$ (since $777 > 81 \cdot 8$) and negative solely at $i = 1$ ($a_3[9] = -845640 < 0$). That single negative pivot isolates $A_9$ on one side ($845640 A_9 = 12663 x - r_3 + \sum_{i \ge 2} a_3[9i] A_{9i} + 18z \ge 12663\cdot 243 - 2832165 = 244944$, with $y_3 = 0, z_3 = 18 \ge 0$), forcing the lower bound $A_9 \ge \frac{244944}{845640} = \frac{42}{145} > 0$. Since every nonzero codeword $c \in \mathbb{F}_3^n$ pairs with its distinct additive inverse $-c = 2c$ of equal Hamming weight ($\mathrm{char}\,\mathbb{F}_3 = 3 \ne 2$), $2 \mid A_w$ for every $w \ge 1$; hence $[\frac{42}{145}, \frac{6}{5}] \cap 2\mathbb{Z} = \emptyset$.

**Conclusion:** No projective $9$-divisible ternary linear code of length $n = 77$ exists in **any** dimension $k \ge 1$, permanently removing `77` from Kurz's open list `{70, 77, 99, 100, 101, 102, 113, 114, 115, 128}` in `Lemma 7.8` (`arXiv:2112.11763`), leaving `70` as the smallest open length listed in `Lemma 7.8`.

---

## 2. Theorem `V01-B`: Exact $k \ge 10$ Dimension Lower Bound for Projective $16$-Divisible Binary Length $n = 130$

For $q = 2, \Delta = 16, n = 130$ (`Lemma 7.4` / Research Problem):
1. **Projectivity ($k \le 7$):** $2^7 - 1 = 127 < 130$.
2. **$k = 8$ elimination:** Multiplier $u_{\mathrm{bin}} = (3300, -115, 2, 0, 0)$ satisfies $P_{u_{\mathrm{bin}}}(16i) = \sum_{t=0}^2 u_{\mathrm{bin},t}\binom{130-16i}{t} = (64-16i)(80-16i) = 256(i-4)(i-5) \ge 0$ for all $i \in \mathbb{Z}$, yielding $x = 2^{k-4} \ge \frac{128}{7}$; because $k \le 8$ requires $x \le 16 < \frac{128}{7}$, no such code exists for $k \le 8$.
3. **$k = 9$ ($x = 32$) box bounds + exact $3\times 3$ scan** (using normalization $x_b = -\sum_t u_t 2^{4-t}\binom{130}{t}$, $r_b = -\sum_t u_t\binom{130}{t}$, RHS $= -x_b x + r_b$):
   - From $u_{\mathrm{bin}}$ ($x_b = -280$, $r_b = -5120$, so RHS $= 280\cdot 32 - 5120 = 3840$ at $k=9$; coefficients `[3072, 1536, 512, 0, 0, 512, 1536, 3072]`): $3072 A_{16} \le 3840 \implies A_{16} \le \frac{5}{4}$ ($A_{16} \in \{0,1\}$), $1536 A_{32} \le 3840 \implies A_{32} \le \frac{5}{2}$ ($A_{32} \in \{0,1,2\}$), $512 A_{48} \le 3840 \implies A_{48} \le \frac{15}{2}$ ($A_{48} \in \{0,\dots,7\}$).
   - From $u_{\mathrm{bin},2} = (376200, -16295, 454, -6, 0)$ ($x_{b,2} = -6440$, $r_{b,2} = 81920$, so RHS $= 6440\cdot 32 + 81920 = 288000$ at $k=9$), which satisfies $P_{u_{\mathrm{bin},2}}(16i) = 4096(i-1)(i-4)(i-5) \ge 0$ for all $i \ge 1$ and $B_3$ coefficient $12 \ge 0$: $147456 A_{112} \le 288000 \implies A_{112} \le \frac{125}{64} < 2$ ($A_{112} \in \{0,1\}$) and $344064 A_{128} \le 288000 \implies A_{128} \le \frac{375}{448} < 1$ ($A_{128} = 0$).
   - Exhaustive exact $\mathbb{Q}$ resolution of the $t \in \{0, 1, 2\}$ system for $(A_{64}, A_{80}, A_{96})$ yields **0** nonnegative integer solutions across BOTH the proven `96`-tuple box (`A_16 <= 1, A_32 <= 2, A_48 <= 7, A_112 <= 1, A_128 = 0`) AND the 2x-widened `2,304`-tuple box (`A_16 <= 2, A_32 <= 5, A_48 <= 15, A_112 <= 3, A_128 <= 1`).

**Conclusion:** Every projective $16$-divisible binary code of length $n = 130$ must have dimension $k \ge 10$.

---

## 3. Audit Note on `Lemma 7.12` ($q = 5, \Delta = 5, n = 40$)

Inspection of Kurz's commented-out `[39, 4]_5` extension (`chap_div_codes_arxiv_rev.tex`, lines 3626–3684) shows nonzero weights `{5, 28, 29, 31, 32, 33, 34, 36, 37}`, so that construction is not $5$-divisible; `n = 40` remains open for $k \ge 5$.

---

## 4. Verification Summary (`5-ZERO`)

Executed `/usr/bin/python3 -I -B -O verify_v01_kurz_n77_and_n130_k9.py`:
- `Theorem V01-A`: PROVED (`[42/145, 6/5] \cap 2\mathbb{Z} = \emptyset` at $k=9$, $k \le 8$ and $k \ge 10$ excluded).
- `Theorem V01-B`: PROVED (`0/96` proven 1x-box hits and `0/2,304` 2x-widened box hits at $k=9$, $k \le 8$ excluded).
- `POSCTRL 2/2`: $\mathrm{PG}(2,3)$ $[13,3]_3$ simplex (`{9: 26}`) and $\mathrm{PG}(4,2)$ $[31,5]_2$ simplex (`{16: 31}`).
- `NEGCTRL 3/3`: (1) $A_9 = 2$ violates $u_1$ at $n=77, k=9$ ($1620 > 972$); (2) $n=130, k=10$ is MacWilliams $t=0\dots 3$ integer-feasible `(0, 0, 22, 914, 84, 3, 0, 0, 14)`; (3) dropping 1 point from $\mathrm{PG}(4,2)$ produces weight `15` (breaks $16$-divisibility).
