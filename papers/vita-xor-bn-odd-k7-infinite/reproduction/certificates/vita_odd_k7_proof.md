# Proof Certificate — `XOR_BN_ODD_K7_INFINITE`

## 1. Universal Arbitrary Odd-$k$ Nilpotent Green Identity (`m0_sq_eq_p2_universal`)
For any $k = 2m + 1 \ge 5$, any $R \ge m$ ($M = 2R$), define on $\mathbb{F}_2[Z_{2R}]$:
$$M_0 = P + B(P^2)(I + P^R), \qquad B(P^2) = \sum_{j=0}^{m-1} P^{2j}.$$
Because $2j \le 2m - 2 < R$ (when $R \ge k - 2$), all $1 + 2m = k$ shift residues in $\{1\} \cup \{2j\} \cup \{R + 2j\}$ are pairwise distinct modulo $2R$. Since $(I + P^R)^2 = I + P^{2R} = 0$ in $\mathbb{F}_2$ and $B(P^2)$ commutes with $P$ and $I + P^R$,
$$M_0^2 = P^2 \implies (M_0 + xI)^2 = P^2 + x^2 I,$$
yielding the closed-form inverse $(M_0 + xI)^{-1} = (M_0 + xI)\sum_{j=0}^{R-1} x^{2R - 2 - 2j} P^{2j} / (x^{2R} + 1)$ for every odd $k \ge 5$ (`VitaXorBnOddK7.m0_sq_eq_p2_universal`, Lean 4 `Init`, `0 sorryAx`).

## 2. Unconditional `7-7-XOR-BN` `1`-Node Controllability Across All Odd $n \ge 15$
- **$n = 15$ (`k = 7`):** Circulant shifts `[0,1,2,3,4,5,6]` on $Z_{14}$ with `7`-matching split `C = [0, 7, 8, 4, 9, 6, 10]` is `7`-regular and `1`-controllable (`rank = 15/15`).
- **$n = 4t + 1 \ge 17$:** `C_sym = [(1,0), (3,0), (6,0), (5,0), (6,1), (7,1), (7,0)]`.
  - Base orders `n = 17, 21, 25` (`R < 14`) verified explicitly (`rank = n`).
  - For all `R >= 14` (`n >= 29`): symbolic $8 \times 8$ and $9 \times 9$ Weinstein-Aronszajn determinants over $\mathbb{F}_2[x, T]$ give `cp(x=0) = 1` (nonsingular mod $x$), stripped $T$-resultant `gcd(r1, r2) = 433` (Rabin-irreducible degree 8, `ord(x) = 51`), and zero common roots `(cp, cf_n1, cf_0)` at `T = x^R` across all `51` residues of $R$ (`hit_bad = None`, verified in Lean 4 `k7_4t1_period_safe`).
- **$n = 4t + 3 \ge 19$:** `C_sym = [(4,1), (2,0), (6,0), (3,0), (8,1), (7,0), (6,1)]`.
  - Base orders `n = 19, 23, 27` (`R < 15`) verified explicitly (`rank = n`).
  - For all `R >= 15` (`n >= 31`): `cof_{(0,3)}(x=0) = 1` (closes $x = 0$), stripped $T$-resultant `gcd(r1, r2) = 6039` (Rabin-irreducible degree 12, `ord(x) = 35`), and zero common roots `(cp, cf_n1, cf_0)` at `T = x^R` across all `35` residues of $R$ (`hit_bad = None`, verified in Lean 4 `k7_4t3_period_safe`).
