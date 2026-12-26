# Exact All-Capture State-Space Bounds, Facing-King Exclusion, and Chiral Reachability Obstruction in Korean Chess (Janggi)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**ORCID:** 0009-0007-6512-3326  
**Date:** 2026-12-09  

## Abstract

Prior static counts of Korean chess (Janggi) positions either fail arithmetic reproducibility—Park (arXiv:1507.06401) reports $M_{\mathrm{Park}} = 235\,103\,954\,659\,801\,304\,018\,684\,123\,148\,785\,542\,989\,018\,468 \approx 2.3510 \times 10^{44}$—or count only capture-free $32$-piece boards ($N_{32} = 801\,267\,571\,137\,601\,712\,921\,706\,423\,912\,057\,030\,623\,232\,000 \approx 8.0127 \times 10^{44}$), which strictly undercounts the full state space with captures. Using exact arbitrary-precision integer and rational arithmetic (`verify_janggi_exact_complexity.py`, pure Python 3.9+ stdlib, zero floating-point operations), we prove four unconditional combinatorial theorems: (1) a closed-form $5$-region multinomial formula matches an independent $90$-intersection dynamic program identically across all $324$ fixed-piece capture signatures $(a_A, a_B, s_A, s_B) \in \{0,1,2\}^2 \times \{0,\dots,5\}^2$, reproducing $P(2,5,2,5) = 1\,457\,601\,002\,568\,716\,544$; (2) combining all $324$ fixed-piece signatures with the exact major-piece generating polynomial $(1 + x + x^2/2)^8$ yields the exact all-capture static configuration count $N_{\mathrm{full}} = 2\,870\,116\,040\,986\,980\,773\,201\,799\,732\,849\,914\,138\,750\,908\,392 \approx 2.8701 \times 10^{45}$ ($3.581970\times$ larger than $N_{32}$ and $12.2079\times$ larger than $M_{\mathrm{Park}}$; $2 N_{\mathrm{full}} \approx 5.7402 \times 10^{45}$ with side-to-move), refuting the claim that $N_{32}$ is an upper bound on Janggi's state space; (3) exact exclusion of facing kings (same palace file with zero intervening pieces) removes $N_{\mathrm{face}} = 70\,714\,231\,586\,104\,403\,743\,658\,604\,908\,785\,479\,393\,211\,131$ configurations ($2.4638\%$ of $N_{\mathrm{full}}$), tightening the exact non-facing upper bound to $N_{\mathrm{noface}} = 2\,799\,401\,809\,400\,876\,369\,458\,141\,127\,941\,128\,659\,357\,697\,261 \approx 2.7994 \times 10^{45}$ (still $3.493717\times$ larger than $N_{32}$); and (4) we prove $M_{\mathrm{Park}} \bmod P(2,5,2,5) = 1\,439\,861\,521\,686\,080\,868 \neq 0$ ($\gcd = 108$), and completely solve the $K_A K_B R$ endgame reachability problem by exact breadth-first search, proving that the $8\,676$ legal non-facing directed states partition exactly into two strictly disconnected chiral components ($\mathrm{file}(K_B) < \mathrm{file}(K_A)$ and $\mathrm{file}(K_A) < \mathrm{file}(K_B)$) of $4\,257$ states each plus exactly $162 = 3 \times 54$ zero-indegree Garden-of-Eden screened-check states.

## 1. Theorem 1: Five-Region Multinomial Identity Across All 324 Capture Signatures

The $90$-intersection Janggi board ($9$ files $f \in \{0,\dots,8\}$ by $10$ ranks $r \in \{0,\dots,9\}$) partitions into five disjoint regions with respect to the placement of kings ($K_A, K_B$), guards ($a_A, a_B \in \{0,1,2\}$), and pawns ($s_A, s_B \in \{0,\dots,5\}$):
- Palace A ($P_A$, $9$ intersections): may hold $K_A$, Side-A guards, or Side-B pawns.
- Palace B ($P_B$, $9$ intersections): may hold $K_B$, Side-B guards, or Side-A pawns.
- Side-A non-palace back ranks ($18$ intersections): may hold Side-B pawns only.
- Side-B non-palace back ranks ($18$ intersections): may hold Side-A pawns only.
- Central four ranks $r \in \{3,4,5,6\}$ ($36$ intersections): may hold either side's pawns.

**Theorem 1.** *For every capture signature $(a_A, a_B, s_A, s_B) \in \{0,1,2\}^2 \times \{0,\dots,5\}^2$, the exact number of fixed-piece placements is*
$$P(a_A, s_A, a_B, s_B) = \sum_{\substack{p_A+q_A+r_A = s_A \\ p_B+q_B+r_B = s_B}} 9\binom{8}{a_A}\binom{8-a_A}{p_B} \cdot 9\binom{8}{a_B}\binom{8-a_B}{p_A} \cdot \binom{18}{q_A}\binom{18}{q_B}\binom{36}{r_A}\binom{36-r_A}{r_B}.$$
*This formula agrees identically with an independent $90$-intersection dynamic program across all $324/324$ signatures, including $P(2,5,2,5) = 1\,457\,601\,002\,568\,716\,544$.*

## 2. Theorem 2: Exact All-Capture Generating Function and Refutation of the $N_{32}$ Upper-Bound Claim

Each side possesses four indistinguishable pairs of major pieces (chariots, cannons, horses, elephants), giving $8$ distinguishable piece types each with multiplicity $n_j \in \{0,1,2\}$. On $F = 90 - (2 + a_A + a_B + s_A + s_B)$ remaining free intersections, the exact number of ways to place any subset of these $16$ major pieces is
$$W(F) = \sum_{n_1=0}^{2}\cdots\sum_{n_8=0}^{2} \frac{F!}{(F - \sum_{j=1}^8 n_j)! \prod_{j=1}^8 n_j!} = \sum_{m=0}^{16} c_m \frac{F!}{(F-m)!}, \qquad \sum_{m=0}^{16} c_m x^m = \left(1 + x + \frac{x^2}{2}\right)^8.$$

**Theorem 2.** *Summing $P(a_A, s_A, a_B, s_B) W(F)$ over all $324$ capture signatures yields the exact all-capture static configuration count*
$$N_{\mathrm{full}} = 2\,870\,116\,040\,986\,980\,773\,201\,799\,732\,849\,914\,138\,750\,908\,392 \approx 2.8701 \times 10^{45},$$
*and $2 N_{\mathrm{full}} = 5\,740\,232\,081\,973\,961\,546\,403\,599\,465\,699\,828\,277\,501\,816\,784 \approx 5.7402 \times 10^{45}$ with side-to-move. Compared against the capture-free $32$-piece count $N_{32} = 801\,267\,571\,137\,601\,712\,921\,706\,423\,912\,057\,030\,623\,232\,000$, we have $N_{\mathrm{full}}/N_{32} = 3.581970$. Consequently, $N_{32}$ is not a valid upper bound on Janggi's state-space complexity.*

## 3. Theorem 3: Exact Facing-King Exclusion

Two kings face each other when they share a palace file $f \in \{3,4,5\}$ at ranks $r_A \in \{0,1,2\}$ and $r_B \in \{7,8,9\}$ with all $d = r_B - r_A - 1 \in \{4,5,6,7,8\}$ strictly intervening intersections empty. These $d$ forbidden intersections remove $e_A = 2 - r_A$ squares from $P_A$, $e_B = r_B - 7$ squares from $P_B$, and exactly $4$ squares from the central region.

**Theorem 3.** *Across all $324$ fixed-piece signatures and all $3^8$ major-piece subsets, the exact number of facing-king configurations is*
$$N_{\mathrm{face}} = 70\,714\,231\,586\,104\,403\,743\,658\,604\,908\,785\,479\,393\,211\,131 \approx 7.0714 \times 10^{43} \quad (2.4638\%\text{ of }N_{\mathrm{full}}),$$
*yielding the exact non-facing all-capture upper bound*
$$N_{\mathrm{noface}} = N_{\mathrm{full}} - N_{\mathrm{face}} = 2\,799\,401\,809\,400\,876\,369\,458\,141\,127\,941\,128\,659\,357\,697\,261 \approx 2.7994 \times 10^{45},$$
*which remains $3.493717\times$ larger than $N_{32}$. On the capture-free $32$-piece slice alone, $N_{\mathrm{face},32} = 16\,920\,328\,849\,755\,149\,584\,502\,257\,044\,752\,571\,575\,232\,000$ ($2.1117\%$ of $N_{32}$).*

| Configuration Class | Exact Integer Count | Scientific | Ratio to $N_{32}$ |
|---|---:|---:|---:|
| Park (2015) $M_{\mathrm{Park}}$ | $235\,103\,954\,659\,801\,304\,018\,684\,123\,148\,785\,542\,989\,018\,468$ | $2.3510 \times 10^{44}$ | $0.2934\times$ |
| $32$-piece capture-free $N_{32}$ | $801\,267\,571\,137\,601\,712\,921\,706\,423\,912\,057\,030\,623\,232\,000$ | $8.0127 \times 10^{44}$ | $1.0000\times$ |
| All-capture facing-kings $N_{\mathrm{face}}$ | $70\,714\,231\,586\,104\,403\,743\,658\,604\,908\,785\,479\,393\,211\,131$ | $7.0714 \times 10^{43}$ | $0.0883\times$ |
| All-capture non-facing $N_{\mathrm{noface}}$ | $2\,799\,401\,809\,400\,876\,369\,458\,141\,127\,941\,128\,659\,357\,697\,261$ | $2.7994 \times 10^{45}$ | $3.4937\times$ |
| All-capture static $N_{\mathrm{full}}$ | $2\,870\,116\,040\,986\,980\,773\,201\,799\,732\,849\,914\,138\,750\,908\,392$ | $2.8701 \times 10^{45}$ | $3.5820\times$ |
| All-capture directed $2 N_{\mathrm{full}}$ | $5\,740\,232\,081\,973\,961\,546\,403\,599\,465\,699\,828\,277\,501\,816\,784$ | $5.7402 \times 10^{45}$ | $7.1639\times$ |

## 4. Theorem 4: Divisibility Refutation of $M_{\mathrm{Park}}$ and Exact Chiral Reachability of $K_A K_B R$

**Theorem 4.**
1. *(Divisibility Obstruction)* $M_{\mathrm{Park}} \bmod P(2,5,2,5) = 1\,439\,861\,521\,686\,080\,868 \neq 0$ with $\gcd(M_{\mathrm{Park}}, P(2,5,2,5)) = 108$, proving $M_{\mathrm{Park}}$ cannot be any integer multiple of its own Stage-1 fixed-piece count.
2. *(Exact $K_A K_B R$ Chiral Partition and Garden-of-Eden States)* In the $3$-piece Janggi endgame with King A, King B, and one Side-A Chariot $R$ (exact orthogonal and palace-diagonal moves, non-facing kings, no leaving own king in check, no capture of $R$), there are $7\,128$ static board configurations ($14\,256$ directed), $4\,914$ non-facing board configurations, and exactly $8\,676$ legal directed states. Under exact breadth-first search, these $8\,676$ legal directed states partition into:
   - Two strictly disjoint, mirror-symmetric **chiral components** of exactly **$4\,257$** states each ($\mathrm{file}(K_B) < \mathrm{file}(K_A)$ and $\mathrm{file}(K_A) < \mathrm{file}(K_B)$): because $R$ belongs to Side A, $R$ cannot screen a shared file without checking $K_B$, so neither king can ever legally cross the other's file.
   - Exactly **$162 = 3 \times 54$** strictly unreachable **Garden-of-Eden screened-check states** (where $\mathrm{file}(K_A) = \mathrm{file}(K_B) = \mathrm{file}(R)$ with $r_A < r_R < r_B$ and Side B to move), which have zero legal non-facing predecessors.

## 5. Verification and Negative Controls

Reproduce all exact integers, the $324/324$ DP-to-multinomial verification, facing-king counts, and the $K_A K_B R$ exact BFS via:

```sh
python3 -I -B -O verify_janggi_exact_complexity.py
```

The verifier uses pure Python 3.9+ standard library (`int`, `fractions.Fraction`, `math.comb`, `math.gcd`, `collections.deque`), zero floating-point literals or calls (`floats=0`), and zero `assert` statements (`asserts=0`), passing `7/7` positive control suites and `3/3` negative controls.
