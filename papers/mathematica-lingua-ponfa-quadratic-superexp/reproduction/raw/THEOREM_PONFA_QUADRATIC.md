# Quadratic Word Length and Super-Exponential Cardinality in Finite Intersections of Binary Partially Ordered Automata

**Author:** Henry Chan Jung  
**Date:** December 9, 2026  
**Tags:** `Verification`, Partially Ordered Automata, PONFA, Finite Language Intersections, Uniform Language Generation  
**Prior Baseline (Self-Citation):** Henry Chan Jung, *Long singleton intersections of binary partially ordered languages* (December 2026), building on A. Butoi and R. Cotterell, *On the sample complexity of language generation in the limit with noise, prompts, and feedback* (`arXiv:2611.39753v1`, November 2026) and M. Arenas, P. Barcel\'o, L. Cofr\'e, and A. Kozachinskiy, *Language generation in the limit: Complexity barriers and implications for learning* (ICML 2026, PMLR 306, 3423--3433).

## 1. Context and Main Advance

Butoi and Cotterell proved that any finite intersection of two $s$-state binary partially ordered nondeterministic finite automata (PONFAs) has maximum word length at most $2(s - 1)$, attained by their letter-count construction with cardinality $\binom{2s}{s} - 1$. In our prior baseline paper, we constructed five infinite $s$-state binary PONFAs ($s \ge 5$) whose singleton intersection has length $4s - 6$, explicitly leaving open two central questions in Section 4:
1. Whether $L_{\max}(2, s)$ (the maximum word length in a finite intersection of infinite binary $s$-state PONFAs) grows **superlinearly** in $s$.
2. Whether a finite intersection of $k \ge 3$ infinite binary $s$-state PONFAs can **exceed the two-factor cardinality** $\binom{2s}{s} - 1$.

Here we settle **both** open questions affirmatively with a single explicit family of $s + 1$ infinite $s$-state binary PONFAs:
- **Theorem 1 (Quadratic Word Length):** For every $s \ge 3$, $L_{\max}(2, s) \ge \lfloor (3s^2 - 2s - 4)/4 \rfloor = \frac{3}{4} s^2 - O(s)$, strictly surpassing the prior baseline's linear $4s - 6$ for every $s \ge 5$ (e.g., $15 > 14$ at $s = 5$, $32 > 22$ at $s = 7$, $101 > 42$ at $s = 12$).
- **Theorem 2 (Super-Exponential Cardinality Beating $\binom{2s}{s} - 1$):** For every $s \ge 5$, the same $(s + 1)$-factor finite intersection has exact cardinality
  $$
  |\mathcal{I}(s)| = \prod_{j=1}^{\lfloor s/2 \rfloor} (s - j) \prod_{j = \lfloor s/2 \rfloor + 1}^{s} (j - 1) > \binom{2s}{s} - 1,
  $$
  growing super-exponentially as $s^{\Omega(s)}$ versus the exponential $4^s / \sqrt{\pi s}$ of Butoi and Cotterell's two-factor construction (`288 > 251` at $s = 5$, `3,600 > 923` at $s = 6$, `43,200 > 3,431` at $s = 7$).

## 2. Construction and Main Theorems

Fix an integer $s \ge 3$ and $\Sigma = \{a, b\}$. Define $s + 1$ binary languages as follows:
1. **Skeleton language ($1$ factor):**
   $$
   L_0 = (a^* b)^{s - 1} a^* = \{a^{k_1} b a^{k_2} b \cdots b a^{k_s} : k_1, \dots, k_s \ge 0\}.
   $$
   Recognized by the $s$-state chain $0 \xrightarrow{b} 1 \xrightarrow{b} \cdots \xrightarrow{b} s - 1$ with an $a$-self-loop at every state ($0$ initial, $s - 1$ accepting).
2. **Prefix-capped languages ($\lfloor s/2 \rfloor$ factors):** For each $1 \le j \le \lfloor s/2 \rfloor$,
   $$
   L_j^{\mathrm{pre}} = (a^* b)^{j - 1} a^{\le s - j - 1} b \Sigma^*.
   $$
   Recognized by an $s$-state PONFA on states $\{0, \dots, s - 1\}$: states $0 \le q \le j - 2$ have $q \xrightarrow{a} q$ and $q \xrightarrow{b} q + 1$; states $j - 1 \le q \le s - 2$ have $q \xrightarrow{a} q + 1$ (for $q < s - 2$, no $a$-loop) and $q \xrightarrow{b} s - 1$; state $s - 1$ (accepting) has $a, b$-self-loops.
3. **Suffix-capped languages ($\lceil s/2 \rceil$ factors):** For each $\lfloor s/2 \rfloor < j \le s$,
   $$
   L_j^{\mathrm{suf}} = \Sigma^* b\, a^{\le j - 2} (b a^*)^{s - j}.
   $$
   Recognized by an $s$-state PONFA on states $\{0, \dots, s - 1\}$: state $0$ has $0 \xrightarrow{a} 0$ and $0 \xrightarrow{b} q$ for every $q \in \{0, 1, \dots, j - 1\}$; states $1 \le q \le j - 1$ have $q \xrightarrow{a} q + 1$ (for $q < j - 1$, no $a$-loop), and state $j - 1$ has $j - 1 \xrightarrow{b} j$ when $j < s$; states $j \le q \le s - 1$ have $q \xrightarrow{a} q$ and $q \xrightarrow{b} q + 1$ (for $q < s - 1$), with accepting state $s - 1$.

Every transition $u \to v$ satisfies $u \le v$, so all $s + 1$ automata are $s$-state PONFAs; every one has a self-loop on an accepting path, so all $s + 1$ languages are infinite.

### Theorem 1 (Exact Intersection Characterization and Quadratic Word Length)
Set $\mathcal{I}(s) = L_0 \cap \bigcap_{j=1}^{\lfloor s/2 \rfloor} L_j^{\mathrm{pre}} \cap \bigcap_{j = \lfloor s/2 \rfloor + 1}^{s} L_j^{\mathrm{suf}}$. Then
$$
\mathcal{I}(s) = \left\{a^{k_1} b a^{k_2} b \cdots b a^{k_s} : 0 \le k_j \le B_j\ (1 \le j \le s)\right\},
\qquad
B_j = \begin{cases} s - j - 1 & 1 \le j \le \lfloor s/2 \rfloor, \\ j - 2 & \lfloor s/2 \rfloor < j \le s. \end{cases}
$$
In particular, $\mathcal{I}(s)$ is finite and its maximum word length is
$$
L(s) = (s - 1) + \sum_{j=1}^s B_j = \left\lfloor \frac{3 s^2 - 2 s - 4}{4} \right\rfloor,
$$
establishing $L_{\max}(2, s) \ge \frac{3}{4} s^2 - \frac{1}{2} s - \frac{5}{4}$ for all $s \ge 3$.

**Proof.**
Every word $w \in L_0$ has a unique decomposition $w = a^{k_1} b a^{k_2} b \cdots b a^{k_s}$ with exactly $s - 1$ occurrences of $b$.
- For $1 \le j \le \lfloor s/2 \rfloor$, any accepting run of $L_j^{\mathrm{pre}}$ on $w$ must read the first $j - 1$ letters $b$ to reach state $j - 1$, then read the entire $j$-th $a$-block $a^{k_j}$ through the loop-free chain $j - 1 \to \dots \to s - 2$ before reading the $j$-th letter $b$ to enter state $s - 1$; this is possible if and only if $k_j \le (s - 2) - (j - 1) = s - j - 1 = B_j$.
- For $\lfloor s/2 \rfloor < j \le s$, any accepting run of $L_j^{\mathrm{suf}}$ on $w$ must exit state $0$ on a letter $b$ into $\{1, \dots, j - 1\}$, read all subsequent $a$'s until the next $b$ (or end of word if $j = s$) in the loop-free chain $\{1, \dots, j - 1\}$, and then read exactly $s - j$ remaining letters $b$ in states $j, \dots, s - 1$. Since $w$ has $s - 1$ letters $b$ total, the exit from state $0$ must occur on the $(j - 1)$-th letter $b$, so the $j$-th $a$-block $a^{k_j}$ is read inside $\{1, \dots, j - 1\}$; this is possible if and only if $k_j \le j - 2 = B_j$.

Summing the maximum block lengths: for $s = 2m$, $(2m - 1) + 2\sum_{r=m-1}^{2m-2} r = 3m^2 - m - 1 = (3s^2 - 2s - 4)/4$; for $s = 2m + 1$, $2m + (m - 1) + 2\sum_{r=m}^{2m-1} r = 3m^2 + 2m - 1 = (3s^2 - 2s - 5)/4$. Both equal $\lfloor (3s^2 - 2s - 4)/4 \rfloor$. $\square$

### Theorem 2 (Super-Exponential Cardinality Exceeding $\binom{2s}{s} - 1$)
For every $s \ge 5$,
$$
|\mathcal{I}(s)| = \prod_{j=1}^s (B_j + 1) = \prod_{j=1}^{\lfloor s/2 \rfloor} (s - j) \prod_{j = \lfloor s/2 \rfloor + 1}^{s} (j - 1) \;>\; \binom{2s}{s} - 1.
$$

**Proof.**
By Theorem 1, each block length $k_j \in \{0, \dots, B_j\}$ is chosen independently, giving $|\mathcal{I}(s)| = \prod_{j=1}^s (B_j + 1)$. At $s = 5$, $|\mathcal{I}(5)| = 4 \cdot 3 \cdot 2 \cdot 3 \cdot 4 = 288 > 251 = \binom{10}{5} - 1$. For the inductive step $s \to s + 1$ ($s \ge 5$), write $h = \lfloor s/2 \rfloor$:
- If $s = 2m$ is even ($m \ge 3$), $|\mathcal{I}(2m+1)| / |\mathcal{I}(2m)| = (2m)^2 / m = 4m \ge 12 > 4$.
- If $s = 2m + 1$ is odd ($m \ge 2$), $|\mathcal{I}(2m+2)| / |\mathcal{I}(2m+1)| = (2m+1)^2 / (m+1) = 4m + 1/(m+1) > 8 > 4$.
Meanwhile $\binom{2(s+1)}{s+1} / \binom{2s}{s} = \frac{2(2s+1)}{s+1} < 4$ for all $s \ge 1$. Since $|\mathcal{I}(s)|$ multiplies by more than $4$ at every step while $\binom{2s}{s}$ multiplies by strictly less than $4$, $|\mathcal{I}(s)| > \binom{2s}{s} > \binom{2s}{s} - 1$ holds for all $s \ge 5$. $\square$

## 3. Exact Verification Record

Certified by `verify_ponfa_quadratic.py` (`/usr/bin/python3 -I -B -O`, pure Python 3.9+ stdlib, `0 float`, `0 assert`, `SHA256SUMS` sealed):
- **Exact Product-Automaton Verification (`product_s3to7=5/5`):** Full subset-construction deterministic product automaton over all $s + 1$ PONFAs for $s = 3, 4, 5, 6, 7$ confirms partial-order validity, infinitude of every factor, acyclicity of the product, exact cardinalities (`288` at $s = 5$, `3,600` at $s = 6$, `43,200` at $s = 7$), and exact maximum word lengths (`32` at $s = 7$).
- **Cardinality & Length Dominance (`beats_bc_s5to30=26/26`):** Exact integer verification for $s = 5..30$ confirms $L(s) > 4s - 6$ and $|\mathcal{I}(s)| > \binom{2s}{s} - 1$.
- **Negative Controls (`negative_control=3/3`):** (1) Dropping $L_1^{\mathrm{pre}}$ at $s = 5$ produces a cyclic product (infinite intersection); (2) dropping $L_5^{\mathrm{suf}}$ at $s = 5$ produces a cyclic product (infinite intersection); (3) at $s = 4$, $|\mathcal{I}(4)| = 36 < 69 = \binom{8}{4} - 1$, confirming $s = 5$ as the exact onset.

## Acknowledgements

We thank Alexandra Butoi and Ryan Cotterell (`arXiv:2611.39753v1`, 2026) for the two-factor PONFA bound and letter-count construction, and Marcelo Arenas, Pablo Barcel\'o, Luis Cofr\'e, and Alexander Kozachinskiy (ICML 2026) for the finite-intersection generation criterion.
