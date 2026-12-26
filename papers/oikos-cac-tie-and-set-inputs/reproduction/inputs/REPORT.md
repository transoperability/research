# OIKOS: Tie-Reading Hall Characterization, Filter Reappearance, and Set-Valued Individual Inputs in Classification Aggregation (`arXiv:2611.02984v1` §7)

## 1. Main Theorems Solving Open Questions 1 & 3

Let $N = \{1, \dots, n\}$ ($n \ge 2$), $X = \{x_1, \dots, x_m\}$ ($m$ objects), and $P = \{r_1, \dots, r_p\}$ ($p$ categories, $m \ge p \ge 2$), with single-valued surjective classifications $\mathcal{C} = \{c: X \to P \text{ surjective}\}$ and set-valued surjective classifications $\bar{\mathcal{C}} = \{\bar{c}: X \to 2^P \setminus \{\emptyset\} : \bigcup_{x \in X} \bar{c}(x) = P\}$ as in Fioravanti–Kurata–Stamatis (`arXiv:2611.02984v1`).

### Theorem 1 (Hall Surjective Selection for General Junta Rules $J^{(M_{x,r})}$)
Under the tie reading, a CAC $F : \mathcal{C}^N \to \bar{\mathcal{C}}$ satisfies **Hall's Surjective Selection Condition** iff for every $\mathbf{c} \in \mathcal{C}^N$ and every $T \subseteq P$, $|\{x \in X : F(\mathbf{c})(x) \cap T \neq \emptyset\}| \ge |T|$.
1. **Exact Bipartite Blockage Criterion:** For arbitrary $m \ge p \ge 2$ and arbitrary $N$ (finite or infinite), $J^{(M_{x,r})}$ satisfies Hall's condition **if and only if** there exist no $T \subseteq P$ ($1 \le |T| \le p$) and $K \subseteq X$ with $|K| = m - |T| + 1$ such that every individual $i \in N$ admits a matching of size $|T|$ in the bipartite graph
   $$E_i(K, T) = ((X \setminus K) \times T) \cup \{(x, r) \in K \times T : i \notin M_{x, r}\}$$
   (and, when $T = P$, every $x \in K$ has some $r \in P$ with $i \notin M_{x,r}$).
2. **Exact Phase Transition ($n = 2$ Collapse vs. $m = p = n \ge 3$ Diagonal-Veto Junta):**
   - For **$n = 2$** and all $m \ge p \ge 2$: Hall's condition forces $\bigcap_{x \in X, r \in P} M_{x, r} \neq \emptyset$ (proved by contradiction: if $1 \notin M_{x_1, r_1}$ and $2 \notin M_{x_2, r_2}$, note $r_1 \neq r_2$ by Eq. (16b); taking $T = \{r_1, r_2\}$ and any $K \subseteq X$ of size $m - 1$ containing $\{x_1, x_2\}$ if $p \ge 3$ (`or p=2 trivial since m-1 >= 1`) allows both voters to realize $K \times T$ empty).
   - For **$m = p = n \ge 3$**: define the **diagonal-veto junta** $M_{x_j, r_j} = N \setminus \{j\}$ for $j = 0, \dots, p-1$ and $M_{x,r} = N$ otherwise. This satisfies Eqs. (16a)–(16b) with $\bigcap_{x,r} M_{x,r} = \emptyset$, and satisfies **Hall's Surjective Selection Condition unconditionally** for all $m = p = n \ge 3$: for $1 \le |T| \le p-1$ and $|K| = p - |T| + 1$, $|K \cap T| \le |T| \le p - 1 < n$ leaves some $i \in N \setminus (K \cap T)$ whose missed pair $(i,i)$ lies outside $K \times T$, forcing $i$ (who has only $p - |K| = |T| - 1$ slots in $X \setminus K$) to trigger $M_{x,r}$ in $K \times T$; for $T = P$ ($|K|=1$), $n \ge 3 > 1$ leaves at least $2$ voters triggering all of $K \times P$.

### Theorem 2 (Filter Reappearance & Collapse of Anonymous Quota Rules under Hall)
1. **Filter-Based Oligarchies under Tie Reading:** Every oligarchy $O_+^{\mathcal{F}}$ driven by a proper filter $\mathcal{F}$ with $\bigcap \mathcal{F} = M \neq \emptyset$ satisfies $c_i(x) \in O_+^{\mathcal{F}}(\mathbf{c})(x)$ for all $i \in M$ and hence **satisfies Hall's Surjective Selection Condition** (together with Independence, Unanimity, Category Neutrality, and Object Neutrality), explicitly answering Question 3 affirmatively for filter-generated unanimous rules without Supportiveness.
2. **Collapse of Minority-Rejecting Quota Rules:** Exhaustive evaluation over all $63$ rules satisfying Anonymity, Category Neutrality, Object Neutrality, Independence, and Unanimity on $(m=4, p=3, n=4)$ (`279,936` canonical profiles = $36^4/6$) proves that **exactly $4$ rules satisfy Hall's condition**, all bounded by $J^N \subseteq F \subseteq O_+^N$: `J^N` (`(3,3,7)` — unique supportive survivor), `(3,7,7)`, `(7,3,7)`, and the filter oligarchy `O_+^N` (`(7,7,7)`). For $n = 5, m = 4, p = 3$, even threshold quota rules $|S_r| \ge k$ ($k=2, 3$) augmented with $P$-fallback fail Hall (`m=4 < n=5` counterexamples found explicitly).

### Theorem 3 (Open Question 1: Breakdown of Supporter-Juntas on Set-Valued Individual Inputs $\bar{\mathcal{C}}^N$)
When individual reports lie in $\bar{\mathcal{C}}^N$ (`nonempty subsets c_i(x) \subseteq P` with $\bigcup_x c_i(x) = P$):
1. **Non-Junta Report-Level Grills:** Independence, Supportiveness, Responsibility, and Rejection Stability NO LONGER characterize supporter-coalition juntas $J^{(M_{x,r})}$ (`even under Category Neutrality`). On $(n=2, p=2)$, exhaustive enumeration yields $87$ valid rules, of which **$80$ are non-junta report-level rules**, and **$4$ remain non-junta under Category Neutrality** (e.g., singleton-dictatorial rule: $f(\{0\},\{1\})=\{0\}$ while any multi-membership report $\{0,1\}$ triggers $\{0,1\}$). Instead, Responsibility/Rejection Stability characterizes **report-set grills** (`sets \mathcal{G}_{x,r} of winning voter-report pairs (i, A) with r \in A`).
2. **Anonymity + Category Neutrality Restoration:** Combining Anonymity and Category Neutrality with Supportiveness and Rejection Stability restores $J^N$ completely at $(n=2, p=2)$ (`0` non-junta exceptions out of $87$) and blocks singleton-exclusion on $(n=2, p \ge 3)$ (`if f(\{0\}, \{1,2\}) = \{0\} = f(\{1,2\}, \{0\}), Rejection Stability forces f(\{1,2\}, \{1,2\}) = \emptyset`).

---

## 2. Exact Exhaustive Verification Summary

Executed pure-stdlib `/usr/bin/python3 -I -B -O verification/verify_oikos_cac_20261202.py` (`0` asserts, `0` floats):
- **Positive Controls (`2`):** Confirms Example 2 $F^{2'}$ (`(4,3,2)`) fails Hall while $O_+^N$ passes Hall on all $216$ profiles of `(3,3,3)`.
- **Exhaustive Integer/Bitmask Checks (`15` checks, `0` fails):**
  - `n=2` Junta collapse (`(3,3,2)` and `(4,3,2)`: `0` global-disjoint Hall survivors);
  - Diagonal-veto counterexample (`(3,3,3)` all $216$ profiles + `(3..6)` exact bipartite matching blockage);
  - Complete classification of all $63$ `Anon+CN+ON+Unan` rules on `(4,3,4)` (`279,936` canonical profiles = `36^4/6`, exact 4 survivors `J^N <= F <= O_+^N`) + `n=5, m=4, p=3` quota `k=2, 3` failures;
  - Exact enumeration of all `87` `Supp+Resp+RejStab` rules on set-valued `(n=2, p=2)` (`80` non-junta, `4` CN non-junta, `0` CN+Anon non-junta).
- **Negative Controls (`3`):** `(7,7,6)` failing Hall on `(4,3,4)`, $O_+^N$ violating Supportiveness at `(0,0,0,1)`, and symmetric 2-of-3 junta failing Hall on `(3,3,3)` are all caught.
