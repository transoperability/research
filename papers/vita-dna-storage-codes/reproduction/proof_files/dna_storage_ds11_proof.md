# Analytical Proof: Tightening Song–Cai–Quek (`arXiv:2501.03833v2`) Remark 7 ($d_H \ge 3, d_L \ge 2$)

## 1. Setup & Notation
For $x, x' \in \Sigma_q^n$ ($q \ge 2$, $n \ge 8$) with $d = d_H(x, x') \ge 3$ and $d_L(x, x') \ge 2$:
- By Song–Cai–Quek (`2501.03833v2` Claim 0 & Claim $0'$), $d_L(x,x') \ge 2 \iff \Lambda_0^L = \Lambda_0^R = \emptyset \iff |T^L \cap [i_1+1, i_d]| \ge 1$ and $|T^R \cap [i_1+1, i_d]| \ge 1$.
- Hence $B_{1,1}^{D,S}(x, x') = \Omega_1 \cup \Omega_2$, where $\Omega_1 = \Omega_1^L \cup \Omega_1^R$ arises from $\Lambda_1^L \cup \Lambda_1^R$ (each pair contributing $q$ reads on a 1-wildcard line) and $\Omega_2 = \Omega_2^L \cup \Omega_2^R$ arises from $\Lambda_2^L \cup \Lambda_2^R$ (`<= 16` pairs by Lemma 4(2), contributing $\le 32$ reads).

## 2. Theorem 1 — Universal $\Omega_1$ Wildcard-Collapse Bound ($|\Omega_1| \le 3q - 1$)
We prove unconditionally for ALL $n \ge 4$ and ALL $q \ge 2$ that $|\Omega_1| \le 3q - 1$, immediately sharpening Song–Cai–Quek's Remark 7 bound $4q + 32$ to **$3q + 31$**:

1. **Case $|\Lambda_1^L| \le 1$ and $|\Lambda_1^R| \le 1$:** $|\Omega_1| \le 2q < 3q - 1$ (since $q \ge 2$).
2. **Case $|\Lambda_1^L| = 2$ and $|\Lambda_1^R| \le 1$ (or symmetric):** By Claims 1.1–1.3 (`2501.03833v2`), $|\Lambda_1^L| = 2$ occurs iff $|T^L \cap [i_1+1, i_d]| = 1$ (say $\{j_L^*\}$) with either:
   - (`L1`) $j_L^* \in [i_1+1, i_2]$, giving $\Lambda_{1,1}^L = \{(x_{[n]\setminus i_2}, x'_{[n]\setminus i_d})\}$ and $\Lambda_{1,2}^L = \{(x_{[n]\setminus i_1}, x'_{[n]\setminus i_d})\}$. Both lines pass through $x'_{[n]\setminus i_d}$, so $|\Omega_1^L| \le 2q - 1$; or
   - (`L2`) $j_L^* \in [i_{d-1}+1, i_d]$, giving $\Lambda_{1,3}^L = \{(x_{[n]\setminus i_1}, x'_{[n]\setminus i_{d-1}})\}$ and $\Lambda_{1,2}^L = \{(x_{[n]\setminus i_1}, x'_{[n]\setminus i_d})\}$. Both lines pass through $x_{[n]\setminus i_1}$, so $|\Omega_1^L| \le 2q - 1$.
   Adding $|\Omega_1^R| \le q$ yields $|\Omega_1| \le 3q - 1$.
3. **Case $|\Lambda_1^L| = 2$ AND $|\Lambda_1^R| = 2$:** Both $T^L \cap [i_1+1, i_d] = \{j_L^*\}$ and $T^R \cap [i_1+1, i_d] = \{j_R^*\}$ are singletons, with subcases:
   - (`L1+R1`) Both $j_L^*, j_R^* \in [i_1+1, i_2]$. If $j_L^* > i_1+1$ and $j_R^* > i_1+1$, then $i_1+1 \notin T^L \cup T^R$; if $i_1+1 < i_2$ ($i_1+1 \notin S$), then $x_{i_1} = x'_{i_1+1} = x_{i_1+1} = x'_{i_1}$ contradicts $i_1 \in S$ (`l1_r1_collapse` in Lean 4), while if $i_2 = i_1+1$, then $j_L^*, j_R^* \in [i_1+1, i_2]$ forces $j_L^* = j_R^* = i_1+1$. Thus at least one of $j_L^* = i_1+1$ (forcing $\Lambda_{1,2}^L = \Lambda_{1,1}^L$) or $j_R^* = i_1+1$ (forcing $\Lambda_{1,2}^R = \Lambda_{1,1}^R$) holds, collapsing $\Omega_1^L \cup \Omega_1^R$ to $\le 3$ wildcard lines sharing a common string ($\le 3q - 1$).
   - (`L2+R2`) Symmetrically at $i_d - 1$ (`l2_r2_collapse`), either $j_L^* = i_d$ ($\Lambda_{1,2}^L = \Lambda_{1,3}^L$) or $j_R^* = i_d$ ($\Lambda_{1,2}^R = \Lambda_{1,3}^R$), giving $\le 3q - 1$.
   - (`L1+R2`, or symmetric `L2+R1`) Here $T^R \cap [i_1+1, i_{d-1}] = \emptyset$ and $T^L \cap [i_2+1, i_d] = \emptyset$. At $i_1+1$: either $i_2 = i_1+1$ (so $j_L^* = i_1+1$) or $i_1+1 \notin S \cup T^R$, forcing $x_{i_1+1} = x'_{i_1+1} = x_{i_1} \neq x'_{i_1}$, i.e., $j_L^* = i_1+1$ (`l1_r2_left_forced`). Symmetrically at $i_d$, $j_R^* = i_d$ is forced! Thus BOTH sides collapse simultaneously to $\le 2$ wildcard lines ($\le 2q < 3q - 1$).

Combining with Lemma 4(2) ($|\Omega_2| \le 32$) yields $|B_{1,1}^{D,S}(x, x')| \le 3q + 31$ for all $q \ge 2, n \ge 4$.

## 3. Theorem 2 — Universal $3q + 9$ Lower-Bound Construction ($q \ge 2$)
- **For all $q \ge 3$ and all $n \ge 8$:** For arbitrary prefix $u$ and suffix $v$ of total length $n - 8$, take
  $$x = u \cdot 21010220 \cdot v, \qquad x' = u \cdot 20101210 \cdot v.$$
  - $d_H(x, x') = 5 \ge 3$, $B_1^D(x) \cap B_1^D(x') = \emptyset$ ($d_L(x, x') \ge 2$): deleting inside $u$ or $v$ leaves the 8-core misaligned at $\{2..7\}$, and exhaustive checking inside the 8-core matches $0$ length-7 subsequences.
  - At $q = 3$, $|B_{1,1}^{D,S}(x,x')| = 18$ (`q3_n8_extremal_witness_exact` in Lean 4), decomposed as $|\Omega_1| = 8 = 3(3)-1$ (`3` wildcard lines at cores `...2010*20`, `...20102*0`, `...21012*0`) and $|\Omega_2 \setminus \Omega_1| = 10$.
  - Every extra symbol $c \in \{3, \dots, q-1\}$ occurs in neither $x$ nor $x'$, so it appears in $B_{1,1}^{D,S}(x,x')$ ONLY as a substitution at those `3` distinct wildcard positions (pairwise disjoint since the non-wildcard positions differ over $\{0,1,2\}$). Hence each additional symbol adds exactly `3` new reads:
    $$|B_{1,1}^{D,S}(x, x')| = 18 + 3(q - 3) = \mathbf{3q + 9} \qquad (\text{at DNA } q=4:\; 21 \text{ reads vs Remark 7's } 48).$$
- **For $q = 2$ and all $n \ge 10$:** $x = u \cdot 0001010101 \cdot v$ and $x' = u \cdot 0101101001 \cdot v$ satisfy $d_H = 5, d_L \ge 2$ and achieve $|B_{1,1}^{D,S}(x,x')| = \mathbf{15} = 3(2) + 9$ (`q2_n10_extremal_witness_exact` in Lean 4).
