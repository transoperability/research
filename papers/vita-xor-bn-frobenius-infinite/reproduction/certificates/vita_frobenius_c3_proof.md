# Frobenius-Pair Infinite Constructions for 1-Node Controllable Directed $k$-$k$-XOR-BNs ($k \ge 5$)

**Target:** Christopher H. Fok, Chi-Wing Wong, Wai-Ki Ching, *"On the Minimal Controllability of Boolean Networks With $k$-Regular Dependency Graphs"* (`arXiv:2611.08101v1 [eess.SY]`, 2026-11-05, §3 Theorem 3.15 & §6 Open $k \ge 5$ regime) and `XOR_BN_SYMPLECTIC_BOUND` `C3 OPEN`.

## Theorem 1 (All Even $k = 2m \ge 4$, All $n = 4t \ge 2k$ — Zero Exceptions)
Let $k = 2m \ge 4$ be any even integer and let $n = 4t \ge 2k$ ($r := n/2 = 2t \ge k$ even). Define the circulant matrix $A_{k,n} \in \mathbb{F}_2^{n \times n}$ built from the cyclic shift matrix $P$ ($P \mathbf{e}_j = \mathbf{e}_{(j+1)\bmod n}$, identifying $\mathbf{e}_1$ with coordinate index $0$):
$$A_{k,n} := I + P + P^2 + P^{r+2} + \sum_{j=1}^{m-2} \bigl(P^{2j+2} + P^{r+2j+2}\bigr).$$
Then $A_{k,n}$ defines a $1$-node controllable ($\mathbf{e}_1$) directed $k$-$k$-XOR-BN.

### Proof
1. **Exact $k$-$k$ Regularity:** Each even index $2j+2$ lies in $\{4, 6, \dots, 2m-2\} \subseteq [4, r-2]$ (since $2m = k \le r$). Its partner $r + 2j + 2$ lies in $\{r+4, r+6, \dots, r+2m-2\} \subseteq [r+4, 2r-2]$. Hence the $4 + 2(m-2) = k$ shifts $\{0, 1, 2, r+2\} \cup \{2j+2, r+2j+2\}_{j=1}^{m-2}$ are pairwise distinct modulo $n = 2r$, so every row and column of $A_{k,n}$ has exact weight $k$.
2. **Frobenius Cancellation over $\mathbb{F}_2$:** Because $\operatorname{char}(\mathbb{F}_2) = 2$ and $P^{2r} = P^n = I$, every added pair satisfies $(P^{2j+2} + P^{r+2j+2})^2 = P^{4j+4} + P^{2r+4j+4} = 2 P^{4j+4} = 0$, and $P^{2r+4} = P^4$. Squaring $A_{k,n}$ gives
   $$A_{k,n}^2 + I = I + P^2 + P^4 + P^{2r+4} + 0 + I = P^2 \implies P^2 \in \mathbb{F}_2[A_{k,n}].$$
3. **Shift Recovery:** Because $r, r+2, 2j+2, r+2j+2$ are all even integers, every term in $A_{k,n}$ except $P$ is a power of $P^2 \in \mathbb{F}_2[A_{k,n}]$:
   $$P = A_{k,n} + I + P^2 + (P^2)^{\frac{r+2}{2}} + \sum_{j=1}^{m-2}\Bigl((P^2)^{j+1} + (P^2)^{\frac{r}{2}+j+1}\Bigr) \in \mathbb{F}_2[A_{k,n}].$$
4. By Proposition 3.11 and Theorem 3.3 of `arXiv:2611.08101v1`, $P \in \mathbb{F}_2[A_{k,n}]$ guarantees $\operatorname{Span}\{A_{k,n}^\ell \mathbf{e}_1 : \ell \ge 0\} = \mathbb{F}_2^n$, hence $1$-node controllability. $\square$

## Theorem 2 ($k = 5$ Frobenius Family for $n = 2r \equiv 2 \pmod 4$, $r \ge 5$ Odd, $3 \nmid r$)
Let $n = 2r \ge 10$ with $r = 2t+1$ odd ($t \ge 2$) and $3 \nmid r$. Define the weight-$5$ circulant matrix
$$A_n := P + (I + P^r) + (P^2 + P^{r+2}).$$
Then $A_n$ defines a $1$-node controllable ($\mathbf{e}_1$) directed $5$-$5$-XOR-BN.

### Proof
1. **Exact $5$-$5$ Regularity:** Since $r \ge 5$ is odd, $\{0, 1, 2, r, r+2\}$ are pairwise distinct modulo $2r$ (`2` even vs `r, r+2` odd, `r >= 5`, `r+2 <= 2r-3` for `r >= 5`).
2. **Squaring & Quotient Reduction:** Over $\mathbb{F}_2$, $A_n^2 = P^2 + (I + P^{2r}) + (P^4 + P^{2r+4}) = P^2 =: R \in \mathbb{F}_2[A_n]$. Since $r = 2t+1$, $P^r = P \cdot R^t$ and $P^{r+2} = P \cdot R^{t+1}$, giving
   $$A_n + I + R = P \cdot Q(R), \qquad Q(x) := 1 + x^t + x^{t+1} \in \mathbb{F}_2[x].$$
3. **Coprimality when $3 \nmid r$:** Any common root $\zeta \in \overline{\mathbb{F}_2}$ of $x^r - 1$ and $Q(x)$ satisfies $\zeta^{2t+1} = 1$ and $1 + \zeta^t + \zeta^{t+1} = 0$. Squaring the second equation using $\zeta^{2t} = \zeta^{-1}$ and $\zeta^{2t+2} = \zeta$ yields
   $$1 + \zeta^{-1} + \zeta = 0 \implies \zeta^2 + \zeta + 1 = 0 \implies \zeta^3 = 1.$$
   Since $3 \nmid r$, no $r$-th root of unity satisfies $\zeta^2 + \zeta + 1 = 0$. Thus $\gcd(Q(x), x^r - 1) = 1$ in $\mathbb{F}_2[x]$. By Bézout's identity, $Q(R)^{-1} \in \mathbb{F}_2[R] \subseteq \mathbb{F}_2[A_n]$, so $P = (A_n + I + R)Q(R)^{-1} \in \mathbb{F}_2[A_n]$. $\square$

*(Remark — `C2` Finite Witness & Shifted-Shift Alignment: across all 75 even-$k$ instances $k \in \{4,6,8,10,12,14\}$, $4 \mid n \in [2k..64]$ and all 55 consecutive $k=5$ dimensions $n \in [6..60]$, `verification/verify_vita_frobenius.py --all` verifies exact $\mathbb{F}_2$ weight and $\operatorname{rank}_{\mathbb{F}_2}(K) = n$: 9 Theorem-2 circulants $[0,1,r,2,r+2]$ with $3 \nmid r$, 4 shifted Frobenius circulants $[0,1,r,s,r+s]$ with $s \in \{4,6\}$ — specifically $s=4$ at $n \in \{18,42,54\}$ and $s=6$ at $n=30$ where $3 \mid r$ beyond Theorem 2 — 34 simple circulants, and 8 explicit 5-permutation non-circulants at $n \in \{6,7,15,28,31,45,56,60\}$.)*
