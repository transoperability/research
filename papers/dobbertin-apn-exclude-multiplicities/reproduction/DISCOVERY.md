# Exact Exclude Multiplicity Spectra and Distance Lower Bounds for the Dobbertin APN Function (`n = 5, 10, 15, 20, 25`) via $O(g \cdot n 2^n)$ 3-FWHT

**Package ID:** `DOBBERTIN_APN_EXCLUDE_N25` 
**Owner:** (v4.2`) · **Contributors:**,, · **Date:** 2026-12-05 KST 

## 1. Problem & Method
Mihaila & Thornburgh (`arXiv:2509.02280v3`, June 6, 2026, **Open Problem 8.1**) ask for lower bounds on the exclude multiplicities $\operatorname{mult}_{G_F}(a, b) = |\{\{x, y, z\} \subseteq \mathbb{F}_{2^n} : x+y+z=a,\; F(x)+F(y)+F(z)=b\}|$ for $(a, b) \notin G_F$ of the Dobbertin APN power function $F(x) = x^d$ on $\mathbb{F}_{2^{5t}}$, $d = 2^{4t}+2^{3t}+2^{2t}+2^t-1$, which yields $d(F, G) \ge e_{\min}(G_F) + 1$ for every other APN function $G \neq F$.

Using multiplicative scaling $(a, b) \mapsto (c a, c^d b)$ with $g = \gcd(d, 2^n - 1) \in \{1, 3\}$ and cubic Walsh sums $W_F(\alpha, \beta)^3$, we reduce the full $2^{2n}$-point spectrum to **$(2g+1)$ 1D Fast Walsh–Hadamard Transforms** of size $2^n$ in exact `__int128` arithmetic (`verification/dobbertin_exclude_fwht.cpp`), achieving $O(g \cdot n 2^n)$ complexity (`5.3s` at $n = 25$). Points $(0, 0)$ and $(1, 1) \in G_F$ are excluded from $e_{\min}/e_{\max}$ (`N(1, 1) = 3 \cdot 2^n - 2` is checked separately as an exact APN invariant).

## 2. Exact Verified Results (`n = 5..25`)
| $n$ ($t$) | $d$ | $g$ | $e_{\min}(G_F)$ | Distance LB $d(F,G) \ge e_{\min}+1$ | $e_{\max}(G_F)$ | Residual $R_n = (2^n-2)-6e_{\min}$ | $\max \|W_F\|$ (Kölsch Thm 2.4) | Time |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 (1) | 29 | 1 | **3** | **4** | 6 | 12 | 12 | 0.000s |
| 10 (2) | 339 | 3 | **159** | **160** | 183 | 68 | 80 | 0.000s |
| 15 (3) | 4,679 | 1 | **5,273** | **5,274** | 5,541 | 1,128 | 576 | 0.001s |
| **20 (4)** | **69,903** | **3** | **174,181** | **174,182** | **175,949** | **3,488** | **4,352** | **0.139s** |
| **25 (5)** | **1,082,399** | **1** | **5,585,909** | **5,585,910** | **5,597,461** | **38,976** | **33,792** | **5.335s** |

## 3. Elementary Universal Property & Verification
- **Universal Nonnegativity:** For any APN graph $S = G_F$ ($|S| = N = 2^n$), the Sidon property implies every unordered triple in $S$ sums outside $S$, so $\sum_{p \notin S} \operatorname{mult}_S(p) = \binom{N}{3}$ over $N^2 - N$ off-graph points, giving mean multiplicity $(N-2)/6$ and $R_n = N - 2 - 6 e_{\min} \ge 0$; integrality of $e_{\min}$ gives $R_n \equiv 2^n - 2 \pmod 6$.
- **Independent Audits:** Independently reproduced `n=5, 10` via 2D WHT and `n=15, 20, 25` via binary execution (`4.988s`), plus reciprocal primitive polynomial cross-check (`0xc001`, `0x120001`, `0x2400001`).
- **Literature Attribution:** $\max |W_F| = q^2(q+1)$ ($q=2^t$) and $g \in \{1, 3\}$ are known results of Kölsch (`arXiv:2611.18907v1`, Nov 13, 2026, Theorem 2.4). An analytic general-$n$ lower bound on $e_{\min}(G_F)$ remains open (`C3`).

STATUS: COMPLETE
