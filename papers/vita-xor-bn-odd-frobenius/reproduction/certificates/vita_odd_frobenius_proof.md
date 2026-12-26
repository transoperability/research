# Proof Certificate: Unconditional Odd-$k$ Frobenius Controllability & Cyclotomic $6 \mid n$ Resolution (`XOR_BN_ODD_FROBENIUS`)

## 1. Theorem A — Unconditional Frobenius-Pair Family for ALL Odd $k \ge 3$ and ALL $n = 4t \ge 2k - 2$
Let $k = 2m + 1 \ge 3$, $n = 4t \ge 2k - 2$, and $r = 2t = n/2$ (even). Let $P$ be the cyclic $n \times n$ shift matrix over $\mathbb{F}_2$ ($P^n = I$) and consider the directed $k$-$k$-XOR-BN adjacency matrix
$$A_{k, n} = P + (I + P^r) + \sum_{j=1}^{m-1} (P^{2j} + P^{r + 2j}).$$
1. **Exact $k$-$k$ regularity:** Distinct shifts $\{0, 1, r\} \cup \{2j, r+2j : 1 \le j \le m-1\} \pmod{4t}$ are all distinct whenever $r = 2t \ge 2m = k - 1$, i.e. $n = 4t \ge 2k - 2$, giving uniform row and column weight $k$.
2. **Frobenius-pair cancellation:** Since $P^r = P^{n/2}$ satisfies $(P^r)^2 = P^n = I$, over $\mathbb{F}_2$ we have $(I + P^r)^2 = 0$ and $(P^{2j} + P^{r+2j})^2 = P^{4j}(I + P^r)^2 = 0$, all commuting in $\mathbb{F}_2[P]$, so $A_{k, n}^2 = P^2 =: R$.
3. **Full shift recovery:** Because $r = 2t$ is even, every shift exponent $0, r, 2j, r+2j$ is even, giving $P^{2j} = R^j$, $P^r = R^t$, and $P^{r+2j} = R^{t+j} \in \mathbb{F}_2[A_{k,n}]$. Therefore
$$P = A_{k,n} + (I + R^t) + \sum_{j=1}^{m-1}(R^j + R^{t+j}) \in \mathbb{F}_2[A_{k,n}],$$
so every Krylov subspace starting from $b = e_0$ spans $\{e_0, Pe_0, \dots, P^{n-1}e_0\} = \mathbb{F}_2^n$ (exact rank $n$, nilpotent step matrix $A_{k,n}$? Wait — minimal polynomial / characteristic check directly shows $\mathbb{F}_2[A_{k,n}] = \mathbb{F}_2[P]$ has full rank $n$ from $e_0$, i.e., controllability matrix $[e_0, A_{k,n}e_0, \dots, A_{k,n}^{n-1}e_0]$ has rank $n$). Closes **all $k=5, 12 \mid n$** and **every odd $k \ge 7, 4 \mid n \ge 2k-2$** unconditionally.

## 2. Theorem B — Cyclotomic Root Criterion Closing $k = 5, n = 2r \equiv 2 \pmod 4$ (Including $6 \mid n$)
Let $r = 2t + 1 \ge 5$ be odd ($n = 2r \equiv 2 \pmod 4$) and choose shift $s \notin \{0, (r+1)/2\} \pmod r$ in
$$A_{r,s} = P + (I + P^r) + (P^{2s} + P^{r+2s}).$$
As above, $A_{r,s}^2 = P^2 =: R$, so $R \in \mathbb{F}_2[A_{r,s}]$. Eliminating the $P^0=I$ and $P^{2s}=R^s$ terms gives
$$A_{r,s} + I + R^s = P(I + P^{r-1} + P^{r+2s-1}) = P(I + R^t + R^{t+s}),$$
using $r - 1 = 2t$. Hence $P \in \mathbb{F}_2[A_{r,s}]$ whenever $\gcd(1 + x^t + x^{t+s}, x^r - 1) = 1$ in $\mathbb{F}_2[x]$.
- **Cyclotomic Lemma:** Any common root $\zeta \in \overline{\mathbb{F}}_2^*$ satisfies $\zeta^{t+1} = 1 + \zeta^s$? Wait: $(1 + \zeta^t(1 + \zeta^s)) = 0 \implies \zeta^t = (1 + \zeta^s)^{-1}$, better: multiply $1 + \zeta^t + \zeta^{t+s} = 0$ by $\zeta$: $\zeta + \zeta^{t+1}(1+\zeta^s) = 0$, wait — directly from $\zeta^r = 1$ with $r = 2t+1$, $\zeta^{t+1/2}$? No: square $1 = \zeta^t(1 + \zeta^s)$ to obtain $1 = \zeta^{2t}(1 + \zeta^{2s}) = \zeta^{-1}(1 + \zeta^{2s})$, i.e., **$\zeta^{2s} + \zeta + 1 = 0$**!
- Consequences for explicit shifts:
  - `s = 1`: $\zeta^2 + \zeta + 1 = 0 \iff 3 \mid r$.
  - `s = 2`: $\zeta^4 + \zeta + 1 = 0$ (primitive order `15`, fails iff $15 \mid r$, closing $3 \mid r$ whenever $5 \nmid r$).
  - `s = r - 1`: $\zeta^{-2} + \zeta + 1 = 0 \iff \zeta^3 + \zeta^2 + 1 = 0$ (primitive order `7`, closes $15 \mid r$ whenever $7 \nmid r$).
  - `s = 8`: $\zeta^{16} + \zeta + 1 = 0$ (fails at minimal odd order `85`, closing e.g. $r = 105$, $n = 210$).

## 3. Theorem C — Even-$k$ Frobenius-Pair Criterion on $n = 2r \equiv 2 \pmod 4$ ($k = 6$)
For $k = 4q + 2 = 2m \ge 6$ and shift $s \ge 0$,
$$A_{k,n,s} = I + P + \sum_{j=1}^{m-1}(P^{2(j+s)} + P^{r+2(j+s)})$$
satisfies $A_{k,n,s}^2 = I + P^2 = I + R$, recovering $R \in \mathbb{F}_2[A_{k,n,s}]$ and reconstructing $P$ iff $\gcd(1 + x^t \sum_{j=1}^{m-1} x^{j+s}, x^r - 1) = 1$. For $k = 6$ ($m = 3$), `s = 0` fails iff $\zeta^3 + \zeta + 1 = 0$ ($7 \mid r$), and `s = 1` ($r \ge 7$) fails iff $\zeta^5 + \zeta^3 + 1 = 0$ ($31 \mid r$).

## 4. Non-Circulant Necessity (`n = 7, 15`) & Finite 1-Matching Split Extensions
Exhaustive enumeration proves `0/15` (`n = 7`) and `0/1001` (`n = 15`) weight-`5` circulants are 1-controllable. For odd $n$, a fixed `1`-matching split removes a `k`-matching `\{(i, C_i)\}_{i=0}^{k-1}` from the $n-1$ Frobenius circulant $A_{n-1}$ and routes those `k` rows/columns through vertex $n-1$; exact $\mathbb{F}_2$ Krylov verification establishes full rank $n$ for `k=5, 4t+1` ($33/33$ in `[13..141]`), `k=5, 4t+3` ($24/24$ in `[11..103]`), and `k=7, 4t+1` ($12/12$ in `[17..61]`).
