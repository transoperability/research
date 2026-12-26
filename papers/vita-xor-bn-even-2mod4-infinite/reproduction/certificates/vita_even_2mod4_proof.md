# Certificate — Complete `6-6-XOR-BN` Closure for All $n = 4t + 2 \ge 14$

## 1. Universal Nilpotent Identity for $k \equiv 2 \pmod 4$
On $\mathbb{F}_2[\mathbb{Z}_{2r}]$, let $P$ be the cyclic shift $(Pw)_i = w_{i+1 \pmod{2r}}$ and $\mathrm{halfNilp}_r = I + P^r$. Because $P^{2r} = I$ over $\mathbb{F}_2$, $(I + P^r)^2 = 0$. For any $\mathbb{F}_2$-linear operator $B$ commuting with $P$ and $(I + P^r)$, setting
$$M_A = P + I + B \circ (I + P^r)$$
gives $M_A^2 = P^2 + I$ universally (`even_2mod4_green_sq_universal`). Consequently, with $y = x + 1$ and $T = y^r$,
$$(M_A + xI)^{-1} = \frac{1}{T^2 + 1} \cdot \Bigl((P + yI) + (I + P^r) B\Bigr) \sum_{t=0}^{r-1} y^{2(r-1-t)} P^{2t}.$$

## 2. Rank-1 Edge-Swap Green Surgery (`comb = (1, 2)`, `swap = (0, 1, 4, 5)`)
Any pure Frobenius circulant with $k \equiv 2 \pmod 4$ has even $m = (k-2)/2$, giving $A(1) = A'(1) = 0$ and failing $1$-controllability at $x = 1$. Perturbing $M_A$ by the rank-1 matrix $\Delta = (e_0 + e_1)(e_4 + e_5)^T$ replaces edges $(0 \to 4, 1 \to 5)$ by $(0 \to 5, 1 \to 4)$, preserving strict $6$-regularity (`deg^+ = deg^- = 6`, loopless) for every odd $r \ge 7$.

Applying the matrix determinant lemma and rank-1 adjugate identity over $\mathbb{F}_2[x, T]$ for all odd $r \ge 11$ ($2s_{\max} + d + 2 = 10 < r$):
- $\chi_M(x, T) = T^2 + (x^7 + x^6 + x^5 + x^4 + x^3 + x^2) T + (x^4 + x^2 + 1)$,
- $(x+1)\,\mathrm{cof}_{0, 1}(x, T) = (x^7 + x^4 + x^2 + x + 1) T + (x^9 + x^8 + x^6 + x^4 + x^3 + x)$,
- $\mathrm{cof}_{0, 2}(x, T) = x^{10} + x^8 + x^6 + x + 1$ (`1347`, strictly independent of $T$).

## 3. Complete Closure
1. $\mathrm{cof}_{0, 2}(x) = 1347$ is Rabin-irreducible over $\mathbb{F}_2[x]$ with multiplicative order $\mathrm{ord}_{1347}(x+1) = 341$.
2. Across the entire period $r \in [1..341]$, $\chi_M(x, (x+1)^r) \not\equiv 0 \pmod{1347}$ (`k6_cof2_period_safe`), proving $\gcd(\chi_M, \mathrm{cof}_{0, 2}) = 1$ for every odd $r \ge 11$.
3. Exact boundary cases $r = 7$ ($n = 14$) and $r = 9$ ($n = 18$) are directly verified in Lean 4 (`k6_n14_verified`, `k6_n18_verified`) and exact $\mathbb{F}_2[x]$ cofactor coprimality.
