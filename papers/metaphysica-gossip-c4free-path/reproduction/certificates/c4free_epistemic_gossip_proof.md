# Exact Optimal Call Complexity `1 + (d+1)(n-2)` for `Gossip_G(d)` on `C4`-Free Connected Graphs and Paths

Primary reference: M. Cooper, A. Herzig, F. Maffre, F. Maris, P. Régnier, *"Simple epistemic planning: generalised gossiping"* (`arXiv:1606.03244v2`) and *"The epistemic gossip problem"*, *Discrete Mathematics* 342(3):654–663 (2019).

## Theorem (General `C4`-Free Lower Bound for All `n >= 4, d >= 1`)
Let $G$ be any connected simple graph on $n \ge 4$ vertices containing no 4-cycle ($C_4$-free), and let $d \ge 1$. Under the shared-all-knowledge epistemic call semantics (`arXiv:1606.03244v2` §2), every valid call sequence establishing $T_{d+1} = \{K_{i_1}\dots K_{i_d} s_j : i_1,\dots,i_d, j \in V(G)\}$ has length at least:
$$M_d(G) \ge 1 + (d+1)(n-2).$$

### Proof
1. **Prefix-Truth Invariant:** At step $0$, only $K_i s_i$ holds ($s_i$ is true). At any call $\mathrm{CALL}_{a,b}$, for every fluent $f$, if $K_a f$ or $K_b f$ held beforehand, then $K_{u_1}\dots K_{u_r} f$ holds afterwards for $r \ge 1, u_1,\dots,u_r \in \{a,b\}$. By induction on calls and $r$:
   - Every true fluent $K_w \psi$ implies that $\psi$ itself already holds (`K_w \psi => \psi`).
   - Thus, if $\psi$ is FALSE before a call $\mathrm{CALL}_{u,v}$, then $\neg K_w \psi$ holds for ALL $w \in V(G)$ before that call.
   - Because $\mathrm{CALL}_{u,v}$ only adds fluents whose outermost modality is $K_u$ or $K_v$, if a single fluent $\psi^*$ holds before call $c_s = \mathrm{CALL}_{u,v}$, the set $B_s(\psi^*) = \{w \in V(G) : K_w \psi^* \text{ holds after } c_s\}$ satisfies:
     - $B_s(\psi^*) = B_{s-1}(\psi^*)$ if $\{u,v\} \cap B_{s-1}(\psi^*) = \emptyset$, and
     - $B_s(\psi^*) = B_{s-1}(\psi^*) \cup \{u,v\}$ otherwise, so $|B_s(\psi^*)| \le |B_{s-1}(\psi^*)| + 1$.

2. **Base Case ($d = 1$, $T_2$):** By Bumby (1981) / Harary–Schwenk (1974) (cited in Cooper et al. §3, Theorem 4 proof), any connected graph $G$ on $n \ge 4$ vertices without a quadrilateral ($C_4$) requires at least $2n - 3 = 1 + 2(n-2)$ calls to distribute all atomic secrets $T_2 = \{K_i s_j\}$.

3. **Inductive Step ($d \to d+1$):** Assume every plan establishing $T_{d+1}$ on $G$ has length $\ge 1 + (d+1)(n-2)$. Let $\pi = (c_1, \dots, c_L)$ establish $T_{d+2}$. Since $T_{d+2} \implies T_{d+1}$ (prefix-truth invariant), there is a minimal index $t \in \{1,\dots,L\}$ such that $T_{d+1}$ holds after $c_t$. By inductive hypothesis on $(c_1,\dots,c_t)$,
   $$t \ge 1 + (d+1)(n-2).$$
   By minimality of $t$, there exists at least one fluent $\psi^* \in T_{d+1}$ that was FALSE immediately before $c_t = \mathrm{CALL}_{i,j}$. By prefix-truth, $\neg K_w \psi^*$ held for ALL $w \in V(G)$ before $c_t$, so after $c_t$ we have $B_t(\psi^*) \subseteq \{i, j\}$, giving $|B_t(\psi^*)| \le 2$.
   For every subsequent step $s \in \{t+1,\dots,L\}$, $|B_s(\psi^*)| \le |B_{s-1}(\psi^*)| + 1$. Since $T_{d+2}$ requires $K_w \psi^*$ for ALL $w \in V(G)$ (so $|B_L(\psi^*)| = n$), we must have
   $$L - t \ge n - 2 \implies L \ge \big(1 + (d+1)(n-2)\big) + (n-2) = 1 + (d+2)(n-2). \quad \square$$

## Corollary (Exact Path & $C_4$-Free Hamiltonian-Path Complexity)
By Proposition 2 of Cooper et al. (`arXiv:1606.03244v2`), every graph $G$ having a Hamiltonian path admits a solution protocol of length $1 + (d+1)(n-2)$ for `Gossip_G(d)`. Pairing with the Theorem above, **every $C_4$-free graph $G$ on $n \ge 4$ vertices with a Hamiltonian path (in particular all paths $P_n$ and all cycles $C_n$ for $n \ge 5$) has exact optimal call length $\mathbf{1 + (d+1)(n-2)}$ for every $d \ge 1$**.
