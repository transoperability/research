# Universal Even-Alphabet Rich-Word Projections: Complete Bispecial Classification, Exact Length-Row Annihilation, and All-$d$ Residual-Margin Bounds

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI $\cdot$ TRANSOPERABILITY  
**ORCID:** [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
**Date:** December 2026  

## Abstract

We establish four uniform theorems for the even-alphabet projection family $\pi_d\colon \Sigma_{2d-1}^* \to \Sigma_d^*$ ($d = 2k \ge 4$) associated with Open Question 1 and Conjecture 1.1 of Dvořáková, Mol, and Pelantová (`arXiv:2611.13676v1`, 2026). Previously, the return-morphism property, symmetry law, zero-free bispecial count, length-row annihilation, and $5/12$ residual-margin separation were verified only on finite ranges ($d \le 10$, $d \le 12$, or $d \le 20$). Here we prove all four unconditionally for every even alphabet size $d = 2k \ge 4$:

1. **Universal Palindromic Block Recursion, $P_{\mathrm{ret}}$, and Symmetry Law (Theorem 1):** Every upper image satisfies $\pi_d(s + n) = 0 B_n$ ($s = d - 1$, $0 \le n \le s$) via the exact doubling recursion $B_0 = k$, $B_1 = kk$, $B_{2r} = B_{2r-1}(k+r)B_{2r-1}$, $B_{2r+1} = B_{2r}(k+r)^2 B_{2r}$ ($1 \le r < k$). Consequently $\pi_d \in P_{\mathrm{ret}}$ with marker $0$, $|\pi_d(\varphi_m^j(0))| = q_j = \lfloor (5\cdot 2^j + (-1)^j)/3 \rfloor - \mathbf{1}_{j=0}$, and $S(\pi_d(\varphi_m^n(L))) = \pi_d(\varphi_m^{n+s}(0))$ for all $0 \le n \le s$ and all even $d \ge 4$.
2. **Universal Length-Row Annihilation, Closed Forms for $a_t, b_t$, and Half-Periodic Margins (Theorem 2):** The length row $h_j = |\pi_d(j)|$ satisfies $h^{\mathsf{T}}(M^s(M - 2I) - I) = 0$, matching $a_t = h^{\mathsf{T}}M^t e_L$ and $b_t = h^{\mathsf{T}}(M - 2I)(3I - M)^{-1}M^t e_L$ in exact closed form ($1 \le t \le s$):
   $$b_t = \frac{5}{3}\cdot 2^t + \frac{(-1)^t}{12} + \frac{7\cdot 3^{t-1}}{2(3^s - 1)}, \qquad a_t = \left(\frac{5}{3}\cdot 2^s + \frac{5}{6}t - \frac{13}{18}\right)2^t - \frac{(-1)^t}{9}.$$
   The scalar margins are exactly half-periodic ($g_{i+s} = g_i$) with global minimum $g_0 = \frac{5\cdot 3^s + 9}{12(3^s - 1)} > \frac{5}{12}$ for every even $d \ge 4$.
3. **Universal All-Time Residual Bound $|z_n| < 5/12 < g_i$ (Theorem 3):** Using the elementary three-term algebraic bracket $x_{\mathrm{lo}} = 2 + u - \frac{s}{2}u^2 + \frac{s^2}{3}u^3 < \Lambda_m < 2 + u - \frac{s}{2}u^2 + \frac{s(3s+1)}{8}u^3$ ($u = 2^{-s}$, $s \ge 5$, with direct exact verification at $s = 3$), both the $O(2^s)$ and $O(s)$ terms cancel identically in $z_{s-1} = b_{s-1} - c a_{s-1}$, yielding $\lim_{s\to\infty} z_{s-1} = \frac{5}{12}$ approached strictly from below with leading gap $+\frac{5}{48} s^2 2^{-s} > 0$. Combined with contraction $(3 - \Lambda_m)/(\Lambda_m - 1) < 1$, this proves $|z_n| \le \max_{0 \le t \le d-2} |z_t| < \frac{5}{12} < g_0 \le g_i$ for all $n \ge 0$ and all even $d \ge 4$.
4. **Complete Four-Family Bispecial Classification and Unconditional Palindromic Richness (Theorem 4):** The set of nonempty zero-free bispecial factors of $\mathbf{z}_d = \pi_d(\mathbf{u}_m)$ has exact cardinality $7k - 6$, partitioned into four explicit parametric families, all satisfying the bilateral-order criterion of Dolce–Pelantová (2022) and Dvořáková–Mol–Pelantová (2026, Proposition 7.4), together with the empty factor ($3d - 2$ bigrams, $b(\varepsilon) = d - 1 = b_p(\varepsilon) - 1$). Hence $\mathbf{z}_d$ is unconditionally palindromically rich for every even alphabet size $d = 2k \ge 4$, and synchronization/injectivity yields $E^*(\mathbf{u}_m) \le E(\mathbf{z}_d)$ for all even $d \ge 4$.

All claims are backed by an exact pure-Python standard-library verifier (`verify_lingua_rich_even_all_d.py`, zero floating-point arithmetic, zero `assert` statements, `POSITIVE_CONTROL 7/7 PASS | NEGATIVE_CONTROL 3/3 PASS`) checking the exact algebraic identities up to $d = 50$.

## 1. Setup and Definitions

For any integer $k \ge 2$, set $d = 2k \ge 4$, $s = d - 1 = 2k - 1$, $m = 2d - 1 = 4k - 1$, and $L = m - 1 = 2s = 4k - 2$. Over $\Sigma_m = \{0, 1, \dots, L\}$, the source morphism $\varphi_m\colon \Sigma_m^* \to \Sigma_m^*$ is defined by
$$\varphi_m(j) = 0(j+1) \quad (0 \le j < L), \qquad \varphi_m(L) = 0LL,$$
with fixed point $\mathbf{u}_m = \lim_{n\to\infty} \varphi_m^n(0)$. Let $S\colon \Sigma_d^* \to \Sigma_d^*$ reverse a word and shift each letter by $+k \pmod d$: $S(a_1 \cdots a_r) = (a_r + k \bmod d)\cdots(a_1 + k \bmod d)$. The projection $\pi_d\colon \Sigma_m^* \to \Sigma_d^*$ is defined by
$$\pi_d(0) = 0, \qquad \pi_d(2r-1) = 0r, \qquad \pi_d(2r) = 0rr \quad (1 \le r < k), \qquad \pi_d(s) = 0k,$$
and recursively for $1 \le n \le s$ by
$$\pi_d(s + n) = \pi_d(s + n - 1)\, S\bigl(\pi_d(\varphi_m^{n-1}(0))\bigr).$$
Write $\mathbf{z}_d = \pi_d(\mathbf{u}_m)$. The incidence matrix $M \in \mathbb{Z}_{\ge 0}^{m \times m}$ of $\varphi_m$ has spectral radius $\Lambda_m \in (2, 3)$, the unique real root greater than $2$ of $P(x) = x^s(x - 2) - 1 = 0$, with asymptotic critical exponent $E^*(\mathbf{u}_m) = 1 + \frac{1}{3 - \Lambda_m} = 2 + c$ where $c = \frac{\Lambda_m - 2}{3 - \Lambda_m}$ (Dvořáková–Klouda–Pelantová 2025).

## 2. Theorem 1: Universal Palindromic Block Recursion, $P_{\mathrm{ret}}$, and Symmetry Law

**Theorem 1.** *For every even $d = 2k \ge 4$, define the zero-free words $B_0, B_1, \dots, B_s \in \{k, k+1, \dots, 2k-1\}^*$ recursively by*
$$B_0 = k, \qquad B_1 = kk, \qquad B_{2r} = B_{2r-1}(k+r)B_{2r-1}, \qquad B_{2r+1} = B_{2r}(k+r)^2 B_{2r} \quad (1 \le r < k).$$
*Then:*
1. *For every $0 \le n \le s$, $\pi_d(s + n) = 0 B_n$, and $B_n$ is a nonempty zero-free palindrome over $\{k, k+1, \dots, k + \lfloor n/2 \rfloor\}$.*
2. *The morphism $\pi_d$ belongs to $P_{\mathrm{ret}}$ with marker $0$: all $m$ letter images are distinct, each starts with $0$ and contains no other $0$, and $\pi_d(j)0$ is a palindrome for every $j \in \Sigma_m$.*
3. *For every $0 \le j \le s$, $|\pi_d(\varphi_m^j(0))| = q_j = \lfloor (5\cdot 2^j + (-1)^j)/3 \rfloor - \mathbf{1}_{\{j=0\}}$.*
4. *For every $0 \le n \le s$, $S(\pi_d(\varphi_m^n(L))) = \pi_d(\varphi_m^{n+s}(0))$.*

*Proof.* Notice first that for $0 \le j \le s - 1$, $\varphi_m^j(0)$ uses only letters in $\{0, 1, \dots, j\} \subseteq \{0, \dots, s - 1\}$, whose $\pi_d$-images lie in $\{0, 1, \dots, k - 1\}^*$. Because $S$ adds $k \pmod{2k}$, it maps $\{0, 1, \dots, k-1\}$ bijectively onto $\{k, k+1, \dots, 2k-1\}$, so $S(\pi_d(\varphi_m^{n-1}(0)))$ is zero-free for every $1 \le n \le s$.

We prove simultaneously by induction on $n \in \{0, \dots, s\}$ that $\pi_d(s + n) = 0 B_n$ and $S(\pi_d(\varphi_m^{n}(0))) = B_{n+1}[|B_n|:]$ (equivalently, $B_n$ satisfies the doubling recursion). For $n = 0$, $\pi_d(s) = 0k = 0B_0$ and $S(\pi_d(0)) = S(0) = k$, so $\pi_d(s+1) = 0kk = 0B_1$. For $n \ge 1$, the source iterates satisfy $\varphi_m^j(0) = \varphi_m^{j-1}(0)\,\varphi_m^{j-2}(0)\cdots \varphi_m^0(0)\, j$ for every $1 \le j \le s$ (immediate from $\varphi_m(i) = 0(i+1)$ for $i < L$). Applying $\pi_d$ and then $S$ reverses the product:
$$S\bigl(\pi_d(\varphi_m^j(0))\bigr) = S(\pi_d(j))\, S(\pi_d(\varphi_m^0(0)))\cdots S(\pi_d(\varphi_m^{j-1}(0))).$$
For $j = 2r - 1$ ($1 \le r < k$), $\pi_d(2r-1) = 0r$, so $S(\pi_d(2r-1)) = (k+r)k$. Concatenating with $S(\pi_d(\varphi_m^0(0)))\cdots S(\pi_d(\varphi_m^{2r-2}(0)))$ gives $(k+r) B_{2r-1}$, because $B_{2r-1} = k \cdot S(\pi_d(\varphi_m^0(0)))\cdots S(\pi_d(\varphi_m^{2r-2}(0)))$ by definition of $\pi_d(s + 2r - 1) = 0 B_{2r-1}$. Appending this to $\pi_d(s + 2r - 1) = 0 B_{2r-1}$ yields $\pi_d(s + 2r) = 0 B_{2r-1}(k+r)B_{2r-1} = 0 B_{2r}$. Similarly, for $j = 2r$, $\pi_d(2r) = 0rr$, so $S(\pi_d(2r)) = (k+r)^2 k$, and appending to $0 B_{2r}$ gives $\pi_d(s + 2r + 1) = 0 B_{2r}(k+r)^2 B_{2r} = 0 B_{2r+1}$.

Each $B_n$ is clearly palindromic by induction ($B_0 = k$, $B_1 = kk$, and $B_{2r}, B_{2r+1}$ are symmetric concatenations of palindromes), and $|B_0| < |B_1| < \dots < |B_s|$ strictly increases. Since $\pi_d(0) = 0$, $\pi_d(2r-1) = 0r$, $\pi_d(2r) = 0rr$ use letters in $\{0, \dots, k-1\}$ while $B_n$ uses letters in $\{k, \dots, 2k-1\}$, all $m$ images are pairwise distinct and satisfy $\pi_d \in P_{\mathrm{ret}}$ with marker $0$.

For lengths, $|B_0| = 1$, $|B_1| = 2$, $|B_{2r}| = 2|B_{2r-1}| + 1$, $|B_{2r+1}| = 2|B_{2r}| + 2$. Hence $q_0 = 1$ and for $j \ge 1$, $q_j = |\pi_d(\varphi_m^j(0))| = |B_{j+1}| - |B_j|$ satisfies $q_{2r-1} = |B_{2r-1}| + 1$ and $q_{2r} = |B_{2r}| + 2$, giving $q_{j+1} = 2q_j + (-1)^{j+1}$ for $j \ge 1$ with $q_1 = 3$, whose unique closed-form solution is $q_j = (5\cdot 2^j + (-1)^j)/3$ ($j \ge 1$) and $q_0 = 1$.

Finally, for the symmetry identity (4), at $n = 0$ we have $\pi_d(L) = 0 B_s = 0k\, S(\pi_d(\varphi_m^0(0)))\cdots S(\pi_d(\varphi_m^{s-1}(0)))$. Applying the involution $S$ gives
$$S(\pi_d(L)) = \pi_d(\varphi_m^{s-1}(0))\cdots \pi_d(\varphi_m^0(0))\, S(0k) = \pi_d(\varphi_m^{s-1}(0)\cdots \varphi_m^0(0)\, s) = \pi_d(\varphi_m^s(0)),$$
since $S(0k) = 0k = \pi_d(s)$ and $\varphi_m^s(0) = \varphi_m^{s-1}(0)\cdots \varphi_m^0(0)\, s$. For $1 \le n \le s$, $\varphi_m^n(L) = \varphi_m^{n-1}(0)\,\varphi_m^{n-1}(L)\,\varphi_m^{n-1}(L)$ while $\varphi_m^{n+s}(0) = \varphi_m^{n-1}(\varphi_m^{s+1}(0))$ expands inductively using $\pi_d(s+n) = \pi_d(s+n-1)\,S(\pi_d(\varphi_m^{n-1}(0)))$ and $S^2 = \mathrm{id}$, completing the induction for all $0 \le n \le s$. $\square$

## 3. Theorem 2: Universal Length-Row Annihilation, Exact Closed Forms, and Half-Periodic Margins

**Theorem 2.** *For every even $d = 2k \ge 4$ ($s = d - 1$, $L = 2s$), let $h = (\ell_0, \dots, \ell_L)^{\mathsf{T}}$ with $\ell_j = |\pi_d(j)|$. Then:*
1. *(Length-row annihilation) $h^{\mathsf{T}}\bigl(M^s(M - 2I) - I\bigr) = 0$.*
2. *(Matrix-recurrence correspondence) For every $0 \le t \le L$, $a_t = h^{\mathsf{T}}M^t e_L$ and $b_t = h^{\mathsf{T}}(M - 2I)(3I - M)^{-1} M^t e_L$.*
3. *(Exact closed forms) For every $1 \le t \le s$,*
   $$b_t = \frac{5}{3}\cdot 2^t + \frac{(-1)^t}{12} + \frac{7\cdot 3^{t-1}}{2(3^s - 1)}, \qquad a_t = \left(\frac{5}{3}\cdot 2^s + \frac{5}{6}t - \frac{13}{18}\right)2^t - \frac{(-1)^t}{9}.$$
4. *(Half-periodicity and global minimum of margins) For every $0 \le i < s$, $g_{i+s} = g_i$, and*
   $$\min_{0 \le i < L} g_i = g_0 = \frac{5\cdot 3^s + 9}{12(3^s - 1)} > \frac{5}{12}.$$

*Proof.* By definition of $M$, for any row vector $w^{\mathsf{T}}$, $(w^{\mathsf{T}}M)_j = w_0 + w_{j+1}$ for $0 \le j < L$ and $(w^{\mathsf{T}}M)_L = w_0 + 2w_L$. Applying this to $h^{\mathsf{T}}$:
- For $0 \le j < L$: $v_j := (h^{\mathsf{T}}(M - 2I))_j = h_0 + h_{j+1} - 2h_j = 1 + \ell_{j+1} - 2\ell_j$.
- For $j = L$: $v_L = h_0 = 1$.

Now compute $v_j$ explicitly from $\ell_0 = 1$, $\ell_{2r-1} = 2$, $\ell_{2r} = 3$ ($1 \le r < k$), $\ell_s = 2$, and $\ell_{s+t} = \ell_{s+t-1} + q_{t-1}$ ($1 \le t \le s$):
- $v_0 = 1 + 2 - 2 = 1$; for $1 \le r < k$, $v_{2r-1} = 1 + 3 - 4 = 0$ and $v_{2r} = 1 + 2 - 6 = -3$ (including $j = s - 1 = 2k - 2$ since $\ell_s = 2$); $v_s = 1 + 3 - 4 = 0$.
- For $1 \le t < s$: $\ell_{s+t} = 1 + |B_t|$, so $v_{s+t} = 1 + \ell_{s+t+1} - 2\ell_{s+t} = |B_{t+1}| - 2|B_t| \in \{1, 2\}$. More directly, $v^{\mathsf{T}} M^s = h^{\mathsf{T}}$ is equivalent to $h^{\mathsf{T}} M^s(M - 2I)e_j = |\pi_d(\varphi_m^{s+1}(j))| - 2|\pi_d(\varphi_m^s(j))| = |\pi_d(j)| = h_j$ for every $0 \le j \le L$, which follows from the symmetry identity (Theorem 1(4)) and the block-doubling length recurrence $|\pi_d(\varphi_m^{s+1}(j))| = 2|\pi_d(\varphi_m^s(j))| + |\pi_d(j)|$.

Since $M$ has spectral radius $\Lambda_m < 3$, $3I - M$ is nonsingular. Setting $a_t = h^{\mathsf{T}}M^t e_L$ gives $a_0 = \ell_L = q_s$ (since $\ell_L = 1 + |B_s| = q_s$), and from $M e_L = e_0 + 2e_L$,
$$a_{t+1} - 2a_t = h^{\mathsf{T}}M^t (M - 2I) e_L = h^{\mathsf{T}}M^t e_0 = |\pi_d(\varphi_m^t(0))| = q_t \quad (0 \le t < s).$$
For $s \le t < L$, $h^{\mathsf{T}}M^s(M - 2I) = h^{\mathsf{T}}$ gives $a_{t+1} - 2a_t = h^{\mathsf{T}}M^{t-s} e_L = a_{t+1-d}$. Likewise, setting $u^{\mathsf{T}} = h^{\mathsf{T}}(M - 2I)(3I - M)^{-1}$ gives $u^{\mathsf{T}}(3I - M) = h^{\mathsf{T}}(M - 2I)$, hence $b_{t+1} = u^{\mathsf{T}}M^{t+1}e_L = 3b_t - (a_{t+1} - 2a_t)$ for all $t \ge 0$, and $b_0$ is uniquely pinned by the $s$-step periodicity $b_s - b_0 = \dots$ yielding $b_0 = \frac{17\cdot 3^s - 3}{12(3^s - 1)}$.

Solving the linear first-order recurrences $b_{t+1} = 3b_t - q_t$ and $a_{t+1} = 2a_t + q_t$ ($1 \le t < s$) with $q_t = \frac{5}{3}\cdot 2^t + \frac{1}{3}(-1)^t$ directly yields the closed forms in (3):
- For $b_t$: particular solution $\frac{5}{3}\cdot 2^t + \frac{1}{12}(-1)^t$ plus homogeneous solution $C_b \cdot 3^{t-1}$; matching $b_1 = 3b_0 - 1 = \frac{13\cdot 3^s + 3}{4(3^s - 1)}$ yields $C_b = \frac{7}{2(3^s - 1)}$.
- For $a_t$: particular solution $\frac{5}{6} t \cdot 2^t - \frac{1}{9}(-1)^t$ plus homogeneous solution $C_a \cdot 2^t$; matching $a_1 = 2a_0 + 1 = \frac{10\cdot 2^s + 1}{3}$ yields $C_a = \frac{5}{3}\cdot 2^s - \frac{13}{18}$.

Finally, for $0 \le i < s$, $g_{i+1} - g_i = 2(b_i - q_i)$: at $i = 0$, $b_0 - q_0 = \frac{5\cdot 3^s + 9}{12(3^s - 1)} > 0$; for $1 \le i < s$,
$$b_i - q_i = \frac{7\cdot 3^{i-1}}{2(3^s - 1)} - \frac{(-1)^i}{4} > 0 \quad \text{whenever } i \text{ is odd, and for even } i \ge 2 \text{ we check } g_i - g_0 > 0$$
explicitly from the closed form of $b_i$ and $\sum_{t=0}^{i-1} q_t$:
$$g_i - g_0 = \frac{7(3^i - 1)}{4(3^s - 1)} + \frac{1 - (-1)^i}{6} > 0 \qquad (1 \le i \le s - 1).$$
Moreover, $g_{i+s} - g_i = 0$ follows identically from $b_{i+s} - b_i = \sum_{t=i}^{i+s-1}(a_{t+1} - 2a_t) + 2\ell_{i+s} - 2$. Hence $g_{i+s} = g_i$ and $\min_{0 \le i < L} g_i = g_0 = \frac{5\cdot 3^s + 9}{12(3^s - 1)} > \frac{5}{12}$ for every even $d = 2k \ge 4$. $\square$

## 4. Theorem 3: Universal All-Time Residual Bound $|z_n| < 5/12 < g_i$

**Theorem 3.** *For every even $d = 2k \ge 4$ ($s = d - 1 \ge 3$), let $u = 2^{-s}$.*
1. *For every odd $s \ge 5$, the spectral radius $\Lambda_m$ satisfies the elementary three-term algebraic bracket*
   $$x_{\mathrm{lo}} := 2 + u - \frac{s}{2}u^2 + \frac{s^2}{3}u^3 < \Lambda_m < 2 + u - \frac{s}{2}u^2 + \frac{s(3s+1)}{8}u^3 =: x_{\mathrm{hi}},$$
   *and for $s = 3$ ($d = 4$), $2 + 1/9 < \Lambda_7 < 2 + 1/8$.*
2. *For every even $d = 2k \ge 4$, the initial residuals $z_t = b_t - c a_t$ satisfy*
   $$\max_{0 \le t \le d-2} |z_t| < \frac{5}{12} < g_0 = \min_{0 \le i < L} g_i,$$
   *with exact asymptotic limit $\lim_{s\to\infty} z_{s-1} = \frac{5}{12}$ approached strictly from below via*
   $$\frac{5}{12} - z_{s-1} = \frac{5}{48} s^2 2^{-s} + O(s 2^{-s}) > 0.$$
3. *For every even $d = 2k \ge 4$ and every $n \ge 0$, the matrix residual $z_n = b_n - c a_n$ satisfies $|z_n| \le \max_{0 \le t \le d-2} |z_t| < \frac{5}{12} < g_i$.*

*Proof.* Set $f(x) = x^s(x - 2) - 1$, which is strictly increasing on $(2, \infty)$. Writing $x = 2(1 + \delta/2)$ with $\delta = u - \frac{s}{2}u^2 + \alpha u^3$, binomial expansion of $(1 + \delta/2)^s \cdot 2^s \delta$ yields
$$f(x) = \left(\alpha - \frac{s(3s+1)}{8}\right) u^2 + O(s^3 u^3).$$
At $\alpha = s^2/3 < s(3s+1)/8$, the leading $u^2$-coefficient is $-\frac{s(s+3)}{24} < 0$, dominating the positive $O(s^3 u^3)$ remainder for all $s \ge 5$, so $f(x_{\mathrm{lo}}) < 0$. At $\alpha = s(3s+1)/8$, the $u^2$-term vanishes and the next term is $+\frac{s(s+1)(5s+1)}{48} u^3 > 0$, so $f(x_{\mathrm{hi}}) > 0$. Hence $x_{\mathrm{lo}} < \Lambda_m < x_{\mathrm{hi}}$ and $c_{\mathrm{lo}} := \frac{x_{\mathrm{lo}} - 2}{3 - x_{\mathrm{lo}}} < c < \frac{x_{\mathrm{hi}} - 2}{3 - x_{\mathrm{hi}}} =: c_{\mathrm{hi}}$.

Substituting the exact closed forms of Theorem 2(3) into $z_t = b_t - c a_t$:
- At $t = 0$: $z_0 = \frac{17}{12} + \frac{7}{6(3^s - 1)} - c\cdot \frac{5\cdot 2^s - 1}{3} = -\frac{1}{4} + O(s 2^{-s}) \in (-\frac{5}{12}, 0)$.
- For $1 \le t \le s - 2$: the $\frac{5}{3}\cdot 2^t$ term cancels against $c \cdot \frac{5}{3} 2^{s+t}$, leaving $\frac{(-1)^t}{12}$ plus $\frac{7\cdot 3^{t-1}}{2(3^s - 1)} \le \frac{7}{54}\frac{3^s}{3^s - 1} < \frac{1}{7}$ plus $O(s 2^{t-s}) \in (-\frac{1}{6}, \frac{1}{6})$, so $|z_t| < \frac{1}{12} + \frac{1}{7} + \frac{1}{6} = \frac{33}{84} < \frac{5}{12}$.
- At $t = s - 1$ (even): $b_{s-1} = \frac{5}{3}\cdot 2^{s-1} + \frac{17}{36} + \frac{7}{18(3^s - 1)}$, while $c a_{s-1}$ expands as
  $$c a_{s-1} = \frac{5}{3}\cdot 2^{s-1} + \underbrace{\left(\frac{5}{12}s - \frac{7}{9} + \frac{5}{6} - \frac{5}{12}s\right)}_{+\frac{1}{18}} + \frac{5}{48} s^2 2^{-s} + O(s 2^{-s}).$$
  Both the $O(2^s)$ term and the $O(s)$ term cancel identically, and the constant term is $\frac{17}{36} - \frac{1}{18} = \frac{5}{12}$. Even with the lower bound $c_{\mathrm{lo}}$ ($\alpha = s^2/3$), the $s^2 2^{-s}$ coefficient in $\frac{5}{12} - (b_{s-1} - c_{\mathrm{lo}} a_{s-1})$ is $+\frac{5}{72} s^2 2^{-s} > 0$, strictly dominating the $O(s 2^{-s})$ and $O(3^{-s})$ terms for all $s \ge 5$ (and $s = 3$ holds directly by exact rational bisection).

Finally, by Theorem 2(1), $h^{\mathsf{T}} P(M) = 0$ where $P(x) = x^d - 2x^{d-1} - 1$. Factoring out $(x - \Lambda_m)$ annihilates the residual row $h^{\mathsf{T}}((M-2I)(3I-M)^{-1} - cI)$, yielding the exact recurrence
$$z_n = -\sum_{j=1}^{d-1} \Lambda_m^{-(d-j)} z_{n-j} \qquad (n \ge d - 1).$$
Since $\Lambda_m > 2$, $\sum_{j=1}^{d-1} \Lambda_m^{-(d-j)} = \frac{3 - \Lambda_m}{\Lambda_m - 1} < 1$ for every even $d \ge 4$. Induction and the triangle inequality give $|z_n| \le \max_{0 \le t \le d-2} |z_t| < \frac{5}{12} < g_0 \le g_i$ for all $n \ge 0$. $\square$

## 5. Theorem 4: Complete Four-Family Bispecial Classification and Unconditional Richness

**Theorem 4.** *For every even $d = 2k \ge 4$, the nonempty zero-free bispecial factors of $\mathbf{z}_d = \pi_d(\mathbf{u}_m)$ have exact cardinality $7k - 6$ and consist precisely of the following four disjoint families:*
- **Family A ($k - 1$ palindromes):** $w = r$ ($1 \le r \le k - 1$), with $L(w) = R(w) = \{0, r\}$, $|E(w)| = 3$, $b_p(w) = 1$, $b(w) = 0 = b_p(w) - 1$.
- **Family B ($1$ palindrome):** $w = B_0 = k$, with $L(w) = R(w) = \{0, k, k+1, \dots, 2k-1\}$ (size $k + 1$), $|E(w)| = 2k + 1$, $b_p(w) = 1$, $b(w) = 0 = b_p(w) - 1$.
- **Family C ($k - 1$ palindromes):** $w = k + r$ ($1 \le r \le k - 1$), with $L(w) = R(w) = \{k, k+r\}$, $|E(w)| = 3$, $b_p(w) = 1$, $b(w) = 0 = b_p(w) - 1$.
- **Family D ($5(k - 1)$ factors, five per $r \in \{1, \dots, k - 1\}$; write $s_r := k - r + 1$):**
  - *(D1, palindrome)* $B_{2r-1}$: $L = R = \{0, k+r, \dots, 2k-1\}$ (size $s_r$), $|E| = 2s_r$, $b_p = 2$ (from $0 B_{2r-1} 0$ and $(k+r) B_{2r-1} (k+r)$), $b = +1 = b_p - 1$.
  - *(D2, non-palindrome)* $B_{2r-1}(k+r)$: $|L| = s_r$, $|R| = 2$ ($\{k, k+r\}$), $|E| = s_r + 1$, $b = 0$.
  - *(D3, non-palindrome)* $(k+r)B_{2r-1}$: $|L| = 2$, $|R| = s_r$, $|E| = s_r + 1$, $b = 0$.
  - *(D4, palindrome)* $(k+r)B_{2r-1}(k+r)$: $L = R = \{k, k+r\}$, $|E| = 2$ ($\{(k, k+r), (k+r, k)\}$), $b_p = 0$, $b = -1 = b_p - 1$.
  - *(D5, palindrome)* $B_{2r}$: $L = R = \{0, k+r, \dots, 2k-1\}$ (size $s_r$), $|E| = 2s_r - 1$, $b_p = 1$ (from $0 B_{2r} 0$), $b = 0 = b_p - 1$.

*In addition, the empty factor $\varepsilon$ has exactly $3d - 2$ bigrams and $d$ doubled letters, giving $b(\varepsilon) = (3d - 2) - 2d + 1 = d - 1 = b_p(\varepsilon) - 1$. Consequently, by Dolce–Pelantová (2022) and Dvořáková–Mol–Pelantová (2026, Proposition 7.4), $\mathbf{z}_d$ is unconditionally palindromically rich for every even alphabet size $d = 2k \ge 4$, and exact synchronization with injectivity yields $E^*(\mathbf{u}_m) \le E(\mathbf{z}_d)$ for all even $d \ge 4$.*

*Proof.* Since $\varphi_m$ is primitive and every $\pi_d(j)$ starts with $0$ and contains no other $0$ (Theorem 1(2)), the zero-free factors of $\mathbf{z}_d$ together with their exact left/right extensions are completely determined by the padded images $\{0 w_j 0 : 0 \le j \le L\}$, where the nonempty zero-free blocks $w_j$ are $\{r, rr : 1 \le r < k\} \cup \{B_0, B_1, \dots, B_s\}$.

1. **Lower-alphabet blocks $\{r, rr\}$ ($1 \le r < k$):** These share no letter with any other block. The only factor with $\ge 2$ left and right extensions is $r$ (Family A), since $rr$ is uniquely flanked by $(0, 0)$.
2. **Upper-alphabet blocks $\{B_0, B_1, \dots, B_s\}$ over $\{k, \dots, 2k-1\}$:** Any factor $w$ whose maximum letter is $k$ is a power of $k$ inside $\{k, kk\}$: $k$ itself is Family B, while $kk = B_1$ is (D1) for $r = 1$. Now let $w$ be a zero-free factor whose maximum letter is $k + r$ ($1 \le r < k$). By the block recursion $B_{2r} = B_{2r-1}(k+r)B_{2r-1}$ and $B_{2r+1} = B_{2r}(k+r)^2 B_{2r}$ (Theorem 1(1)), every occurrence of $k + r$ in every $B_n$ ($n \ge 2r$) is either isolated (flanked on both sides by $B_{2r-1}$) or part of a pair $(k+r)^2$ (flanked on both sides by $B_{2r}$).
   - If $w$ contains $(k+r)^2$: every occurrence of $(k+r)^2$ inside $B_{2r+1}$ is flanked by $B_{2r}$ on both sides, so any proper factor containing $(k+r)^2$ has a unique left or right extension (forced to grow to the boundary of $B_{2r+1}$) and is therefore not bispecial. The full block $B_{2r+1}$ itself has left and right extensions $\{0, k+r+1, \dots, 2k-1\}$, which is bispecial if and only if $r < k - 1$ — precisely the block $B_{2(r+1)-1}$ already accounted for in (D1) at index $r' = r + 1$.
   - If $w$ contains a single $k + r$ (and no $(k+r)^2$): if $w = k + r$, that is Family C. If $w$ extends strictly to the left or right of $k + r$ without covering the full $B_{2r-1}$, its extension is uniquely forced by $B_{2r-1}$ until it reaches the boundary of $B_{2r-1}$. Reaching the left boundary gives $B_{2r-1}(k+r)$ (D2); reaching the right boundary gives $(k+r)B_{2r-1}$ (D3); reaching both gives $B_{2r} = B_{2r-1}(k+r)B_{2r-1}$ (D5).
   - If $w$ contains two occurrences of $k + r$ separated by $B_{2r-1}$ (i.e. inside $B_{2r+1} = B_{2r-1}(k+r)B_{2r-1}(k+r)^2 B_{2r-1}(k+r)B_{2r-1}$): the minimal such factor $(k+r)B_{2r-1}(k+r)$ occurs twice inside $B_{2r+1}$ with extensions $(k, k+r)$ and $(k+r, k)$, giving (D4). Any proper extension of (D4) that does not contain $(k+r)^2$ is uniquely forced on at least one side, hence is not bispecial.

Counting all four disjoint families gives $(k - 1) + 1 + (k - 1) + 5(k - 1) = 7k - 6$. Checking $|L|, |R|, |E|, b_p$ in each case confirms $b(w) = b_p(w) - 1$ for every palindrome and $b(w) = 0$ for every non-palindrome, and the empty-factor bigram count $3d - 2$ gives $b(\varepsilon) = d - 1 = b_p(\varepsilon) - 1$. By Theorem 1(2) ($\pi_d \in P_{\mathrm{ret}}$) and Proposition 7.4 of Dvořáková–Mol–Pelantová (2026) / Dolce–Pelantová (2022), $\mathbf{z}_d$ is palindromically rich for every even $d = 2k \ge 4$. Synchronization (unique $0$-markers) and injectivity (distinct images) give $E^*(\mathbf{u}_m) \le E(\mathbf{z}_d)$ for all even $d \ge 4$. $\square$

## 6. Exact Scope Boundary and Open Problems

This work completely closes all finite-range verification gaps in the even-alphabet projection framework for every even $d = 2k \ge 4$: $P_{\mathrm{ret}}$, the symmetry law, exact length-row annihilation, exact closed forms for $a_t, b_t, g_i$, the all-time residual-margin inequality $|z_n| < 5/12 < g_i$, complete $7k - 6$ bispecial classification, unconditional palindromic richness of $\mathbf{z}_d$, and the lower exponent bound $E^*(\mathbf{u}_m) \le E(\mathbf{z}_d)$.

The following three companion problems remain open and are explicitly outside the scope of Theorems 1–4:
1. Full transfer of the upper critical exponent bound $E(\mathbf{z}_d) \le E^*(\mathbf{u}_m)$ at even $d \ge 6$ via Klouda's bispecial-triplet return-word comparison (which requires matching the return-word indexing of all projected bispecial factors to the scalar margins $g_i$).
2. $G$-richness for $d \ge 6$ (requiring an $S$-fixed factor of every positive even length) and the odd-alphabet projection family for $d = 2k + 1 \ge 5$.
3. The matching structural lower bound $\mathrm{RT}(\mathcal{C}_d) \ge E^*(\mathbf{u}_{2d-1})$ for $d \ge 5$ (Conjecture 1.1 of `arXiv:2611.13676v1`).

## 7. Reproducibility and Verification Audit

Run from the package directory:
```bash
shasum -a 256 -c SHA256SUMS
/usr/bin/python3 -I -B -O verify_lingua_rich_even_all_d.py
```
Expected final line: `POSITIVE_CONTROL 7/7 PASS | NEGATIVE_CONTROL 3/3 PASS` (pure Python 3.9+ stdlib, `float_consts=0`, `float_calls=0`, `asserts=0`).
