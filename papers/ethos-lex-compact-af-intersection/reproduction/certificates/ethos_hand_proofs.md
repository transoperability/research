# Hand Proof Certificates — `ETHOS_LEX_COMPACT_AF_INTERSECTION`

## 1. General Inclusion and Nonempty-Stable Collapse (Mirrors `CompactAFIntersection.lean`)
1. Every compact AF $F = (A, R)$ under any conflict-free subsemantics $\sigma$ is strictly loopless: for every $u \in A$, compactness guarantees $u \in S \in \sigma(F) \subseteq \mathrm{cf}(F)$, forcing $(u, u) \notin R$ (`compact_loopless`).
2. Whenever $E_0 \in \mathrm{stb}(F)$, we have $\mathrm{range}_F(E_0) = A$, which is globally range-maximal over $\mathcal{P}(A)$. Hence any $S \in \mathrm{stg}(F)$ (maximal range among $\mathrm{cf}(F)$) or $S \in \mathrm{sem}(F)$ (maximal range among $\mathrm{adm}(F) \supseteq \mathrm{stb}(F)$) must satisfy $\mathrm{range}_F(S) = A$ (`stg_eq_stb_of_nonempty`, `sem_eq_stb_of_nonempty`), yielding $\mathrm{stg}(F) = \mathrm{sem}(F) = \mathrm{stb}(F)$ whenever $\mathrm{stb}(F) \ne \emptyset$. In particular, for all finite $n$:
   $$\Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n) \subseteq \Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(n) \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n).$$

## 2. Undirected Saturation $156$ and Minimal Asymmetric Obstructions $F_1, F_2$ at $n = 6$
Every unlabeled undirected loopless graph $H = (V, E)$ on $|V| = 6$ admits $\mathrm{stb}(H) = \mathrm{MIS}(H)$ (maximal independent sets) and is compact ($\bigcup \mathrm{MIS}(H) = V$, since every vertex extends to some MIS). Different MIS families arise for non-isomorphic graphs $H$, giving $|\{\mathrm{MIS}(H)/S_6\}| = |\mathcal{G}_6| = 156 = \mathrm{A000088}(6) \le |\Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(6)/S_6|$.

Exhaustive evaluation in the archived C++ census log of all `1,540,944` canonical loopless AFs on $n = 6$ reports $|\Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(6)/S_6| = 158 = 156 + 2$ (subject to independent non-C++ verification of the C++ census), with exact symmetric/asymmetric split given by the two signatures:
- **$F_1$ (`10` directed edges):** $\mathrm{stb}(F_1) = \{\{0,1,3\}, \{0,2,4\}, \{1,2,5\}\}$.
- **$F_2$ (`7` directed edges):** $\mathrm{stb}(F_2) = \{\{0,1,4\}, \{0,2,5\}, \{0,4,5\}, \{1,2,3\}\}$.

**Direct proof of non-symmetry via the $\{0,1,2\}$ obstruction:** Suppose an undirected (symmetric) graph $H = (\{0,\dots,5\}, E)$ satisfies $\mathrm{stb}(H) = \mathcal{S}$ for $\mathcal{S} \in \{\mathrm{stb}(F_1), \mathrm{stb}(F_2)\}$.
In **both** $F_1$ and $F_2$, the pairs $\{0,1\}$, $\{0,2\}$, and $\{1,2\}$ each co-occur in an extension:
- In $F_1$: $\{0,1\} \subset \{0,1,3\}$, $\{0,2\} \subset \{0,2,4\}$, $\{1,2\} \subset \{1,2,5\}$.
- In $F_2$: $\{0,1\} \subset \{0,1,4\}$, $\{0,2\} \subset \{0,2,5\}$, $\{1,2\} \subset \{1,2,3\}$.

Since every $S \in \mathrm{stb}(H)$ is conflict-free in $H$, no symmetric edge can connect $0\text{--}1$, $0\text{--}2$, or $1\text{--}2$ in $H$. Therefore $\{0,1,2\}$ is an independent set in $H$ and extends to at least one maximal independent set $T \in \mathrm{MIS}(H) = \mathrm{stb}(H)$ with $\{0,1,2\} \subseteq T$. Yet no set in $\mathrm{stb}(F_1)$ or $\mathrm{stb}(F_2)$ contains $\{0,1,2\}$—contradiction! Hence neither $\mathrm{stb}(F_1)$ nor $\mathrm{stb}(F_2)$ can be realized by any symmetric graph $H$.

## 3. Analyticity & the Proposition 39 Lower Bound $n \ge 7$ (Baumann et al. AIJ 2016, Prop. 39)
In any directed AF realizing a compact signature $\mathcal{S}$, every pair $\{u, v\}$ not co-occurring in any extension carries an *implicit conflict*. In $F_1$ (6 un-cooccurring pairs) and $F_2$ (5 un-cooccurring pairs), every such pair already has at least one directed attack (verified explicitly in `verify_ethos_compact_af_v1.py`), so adding implicit conflicts modifies zero edges. Across all $n \le 6$ (`9,608` canonical `n=5` and `1,540,944` canonical `n=6` AFs), simultaneous augmentation at all implicit conflicts changes zero compact $\mathrm{sem}/\mathrm{prf}$ families (`aug_change = 0` in the C++ log, whose $n = 6$ totals still await independent non-C++ verification); hence every compact $\mathrm{sem}/\mathrm{prf}$ family at $n \le 6$ has an analytic equivalent, and a Proposition 39 counterexample requires $n \ge 7$ arguments.
