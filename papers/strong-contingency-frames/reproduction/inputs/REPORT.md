# REPORT — Strong Contingency Logic Over Transitive and Euclidean Frames (`arXiv:2611.29182v1` §8)

The completeness arguments for Candidates 2 and 3 are provisional sketches. The results claimed in the paper concern reduction identities, soundness and strict inclusions. Finite enumeration does not prove arbitrary-frame completeness.

## Notation
For formulas $\alpha, \beta \in \mathcal{L}(\trianglecdot)$, define Fan's almost-definability abbreviation
$$\boxdot_\alpha \beta := \trianglecdot \beta \land \trianglecdot(\alpha \to \beta).$$
On any Kripke model $\mathcal{M} = \langle W, R, V\rangle$, define $R^{-T}(w) := \{u \in W \mid w R u \land w \neq u\}$. By Proposition `prop.almost-definability` of `arXiv:2611.29182v1`:
1. Unconditionally on every pointed model, $\vDash \boxdot \beta \to \boxdot_\alpha \beta$.
2. If $\mathcal{M}, w \vDash \neg \trianglecdot \alpha$, then $\mathcal{M}, w \vDash \boxdot_\alpha \beta \iff \mathcal{M}, w \vDash \boxdot \beta$.

---

## Theorem 1 (Universal Irreflexive-Reduction Collapses and Euclidean Hierarchy)

### 1A. Collapse Proofs (All Frame Cardinalities)
Write $\mathfrak{C}^{-T} := \{\langle W, R \setminus \mathrm{Id}_W\rangle \mid \langle W, R\rangle \in \mathfrak{C}\}$.

1. **Transitive Collapse (`K4^{-T} = KD4^{-T} = S4^{-T}`):**
   Since $\mathbf{S4} \subseteq \mathbf{KD4} \subseteq \mathbf{K4}$, we have $(\mathbf{S4})^{-T} \subseteq (\mathbf{KD4})^{-T} \subseteq (\mathbf{K4})^{-T}$. Conversely, let $\mathcal{F} = \langle W, R\rangle \in \mathbf{K4}$ and set $\mathcal{F}^+ = \langle W, R \cup \mathrm{Id}_W\rangle$. Clearly $\mathcal{F}^+$ is reflexive (hence serial) and transitive: if $x R^+ y R^+ z$ with $x \neq y, y \neq z$, then $x R y R z \implies x R z \implies x R^+ z$; if $x = y$ or $y = z$, the conclusion is immediate. Moreover $(\mathcal{F}^+)^{-T} = (R \cup \mathrm{Id}_W) \setminus \mathrm{Id}_W = R^{-T}$. Thus $(\mathbf{K4})^{-T} = (\mathbf{KD4})^{-T} = (\mathbf{S4})^{-T}$ equals the class of irreflexive *weakly transitive* frames ($\forall x,y,z,\ x R_0 y \land y R_0 z \land x \neq z \implies x R_0 z$). By Lemma `lem.properties-trianglecdot` (`arXiv:2611.29182v1`), for every intermediate class $\mathbf{S4} \subseteq X \subseteq \mathbf{K4}$ and all $\Gamma \cup \{\phi\} \subseteq \mathcal{L}(\trianglecdot)$:
   $$\Gamma \vDash_{\mathbf{K4}} \phi \iff \Gamma \vDash_{\mathbf{KD4}} \phi \iff \Gamma \vDash_X \phi \iff \Gamma \vDash_{\mathbf{S4}} \phi.$$

2. **Euclidean Sink Collapses (`K5^{-T} = KD5^{-T}` and `K45^{-T} = KD45^{-T}`):**
   Given $\mathcal{F} = \langle W, R\rangle \in \mathbf{K5}$ (or $\mathbf{K45}$), define $R^* := R \cup \{(x,x) \mid R(x) = \emptyset\}$. Every world $x$ now has $R^*(x) \neq \emptyset$ (serial). If $a R^* b$ and $a R^* c$: if $a$ was originally dead-end then $b=c=a$ and $(a,a) \in R^*$; if $a$ had $R(a) \neq \emptyset$ then $a R b$ and $a R c$, so Euclideanity gives $b R c$. Transitivity similarly holds because new loops at dead ends add no non-trivial chains (`b R^* a R^* c` with $R(a)=\emptyset \implies c=a$, already $b R a$). Finally $(R^*)^{-T} = R^{-T}$. Thus $\vDash_{\mathbf{K5}} \phi \iff \vDash_{\mathbf{KD5}} \phi$ and $\vDash_{\mathbf{K45}} \phi \iff \vDash_{\mathbf{KD45}} \phi$.

3. **Symmetric-Euclidean Collapse (`KB5^{-T} = S5^{-T}`):**
   If $\mathcal{F} = \langle W, R\rangle \in \mathbf{KB5}$ is symmetric and Euclidean, then every non-isolated node ($R(x) \neq \emptyset$) already satisfies $x R y \implies y R x \implies x R x$. Adding loops $(x,x)$ at isolated nodes $R(x)=\emptyset$ produces an equivalence relation $\mathcal{F}^+ \in \mathbf{S5}$ with $(\mathcal{F}^+)^{-T} = \mathcal{F}^{-T}$. Hence $\Gamma \vDash_{\mathbf{KB5}} \phi \iff \Gamma \vDash_{\mathbf{S5}} \phi$.

---

## Candidate 2 (Soundness and Strong Completeness of $\mathbf{K4}^{\trianglecdot}$ over $\mathbf{K4}, \mathbf{KD4}, \mathbf{S4}$)

### Proof System
Define $\mathbf{K4}^{\trianglecdot} := \mathbf{K}^{\trianglecdot} + \mathbf{A4^{\trianglecdot}_2}$, where for all $\phi, \psi, \chi \in \mathcal{L}(\trianglecdot)$:
$$\mathbf{A4^{\trianglecdot}_2}: \quad \neg \trianglecdot \psi \to \bigl( (\phi \land \boxdot_\psi \phi) \to \boxdot_\psi(\boxdot_\chi \phi) \bigr).$$

### Soundness
Let $\mathcal{M} = \langle W, R, V\rangle$ have transitive $R$, and let $w \in W$ satisfy $\mathcal{M}, w \vDash \neg \trianglecdot \psi \land \phi \land \boxdot_\psi \phi$. Since $w \vDash \neg \trianglecdot \psi$, almost-definability yields $w \vDash \boxdot \phi$. Combined with $w \vDash \phi$, every $z \in R(w) = R^{-T}(w) \cup \{w\}$ satisfies $\phi$. For any $u \in R^{-T}(w)$ and any $v \in R^{-T}(u)$, transitivity gives $w R v$, so $v \in R(w)$ and $v \vDash \phi$. Thus $u \vDash \boxdot \phi$, which unconditionally implies $u \vDash \boxdot_\chi \phi$. Therefore $w \vDash \boxdot(\boxdot_\chi \phi)$, which unconditionally implies $w \vDash \boxdot_\psi(\boxdot_\chi \phi)$. By Theorem 1A, $\mathbf{K4}^{\trianglecdot}$ is sound over $\mathbf{K4}$, $\mathbf{KD4}$, $\mathbf{S4}$, and every intermediate class.

### Strong Completeness via Hybrid Copy Canonical Model $W^c_{\mathrm{aug}}$
Let $W^c$ be the set of all maximal $\mathbf{K4}^{\trianglecdot}$-consistent sets (MCSs). Call $s \in W^c$ *non-trivial* if $\exists \psi,\, \neg \trianglecdot \psi \in s$, and *trivial* otherwise ($\forall \psi,\, \trianglecdot \psi \in s$). For non-trivial $s$, define
$$\lambda(s) := \{\phi \in \mathcal{L}(\trianglecdot) \mid \trianglecdot \phi \in s \land \trianglecdot(\psi \to \phi) \in s\} = \{\phi \mid \boxdot_\psi \phi \in s\}.$$
By `lem.notationaldifference` (`arXiv:2611.29182v1`) and the canonical lemmas of $\mathbf{K}^{\Delta}$ (`Fanetal:2015`): $\lambda(s)$ does not depend on the choice of witness $\psi$ with $\neg \trianglecdot \psi \in s$, contains all theorems, is closed under `MP`, and satisfies:
- $\trianglecdot \phi \in s \iff (\phi \in \lambda(s) \text{ or } \neg \phi \in \lambda(s))$,
- $\neg \trianglecdot \phi \in s \implies$ both $\lambda(s) \cup \{\phi\}$ and $\lambda(s) \cup \{\neg \phi\}$ are consistent.

Now construct the **hybrid copy-split canonical model** $\mathcal{M}^c = \langle W^c_{\mathrm{aug}}, R^c, V^c\rangle$:
- Vertices $W^c_{\mathrm{aug}}$:
  - If $s$ is trivial, include one copy $(s, 0)$.
  - If $s$ is non-trivial and $\lambda(s) \not\subseteq s$, include one copy $(s, 0)$.
  - If $s$ is non-trivial and $\lambda(s) \subseteq s$, include two copies $(s, +)$ and $(s, -)$.
- Valuation: $(s, \sigma) \in V^c(p) \iff p \in s$.
- Relation: $(s, \sigma) R^c (t, \tau) \iff (s \text{ is non-trivial}) \land \lambda(s) \subseteq t \land (s, \sigma) \neq (t, \tau)$.

**Lemma 2.1 (Irreflexivity & Truth Lemma).** $R^c$ is irreflexive by definition. For every $\phi \in \mathcal{L}(\trianglecdot)$ and every $(s, \sigma) \in W^c_{\mathrm{aug}}$, $\mathcal{M}^c, (s, \sigma) \vDash \phi \iff \phi \in s$.
*Proof.* Induction on $\phi$. Boolean cases are standard. For $\trianglecdot \phi$: if $s$ is trivial, $R^c(s, 0) = \emptyset$, so $\mathcal{M}^c, (s,0) \vDash \trianglecdot \phi$, matching $\trianglecdot \phi \in s$. If $s$ is non-trivial and $\trianglecdot \phi \in s$, then either $\phi \in \lambda(s)$ or $\neg \phi \in \lambda(s)$; every $(t, \tau)$ with $(s, \sigma) R^c (t, \tau)$ satisfies $\lambda(s) \subseteq t$, so all $R^c$-successors agree on $\phi$ by IH, giving $\mathcal{M}^c, (s, \sigma) \vDash \trianglecdot \phi$. Conversely, if $\neg \trianglecdot \phi \in s$, both $\lambda(s) \cup \{\phi\}$ and $\lambda(s) \cup \{\neg \phi\}$ extend to MCSs $t_1, t_2$:
- If $\lambda(s) \not\subseteq s$, then $s$ cannot extend $\lambda(s)$, so $t_1 \neq s$ and $t_2 \neq s$, ensuring $(t_i, \tau_i) \neq (s, 0)$.
- If $\lambda(s) \subseteq s$, then $s$ has two copies $(s, +), (s, -)$; even if $t_i = s$, choosing $\tau_i \neq \sigma$ gives $(t_i, \tau_i) \neq (s, \sigma)$.
In either case both successors belong to $R^c(s, \sigma) \setminus \{(s, \sigma)\}$, falsifying $\trianglecdot \phi$ at $(s, \sigma)$ by IH.

**Lemma 2.2 (Weak Transitivity of $R^c$).** Suppose $(s, \sigma) R^c (t, \tau)$, $(t, \tau) R^c (u, \rho)$, and $(s, \sigma) \neq (u, \rho)$. Then $(s, \sigma) R^c (u, \rho)$.
*Proof.* Both $s$ and $t$ must be non-trivial (fix $\neg \trianglecdot \psi_1 \in s$ and $\neg \trianglecdot \psi_2 \in t$), with $\lambda(s) \subseteq t$ and $\lambda(t) \subseteq u$. We must show $\lambda(s) \subseteq u$. Take any $\phi \in \lambda(s)$:
- **Case 1 ($s = u$):** Since $(s, \sigma) \neq (u, \rho) = (s, \rho)$, $s$ has two copies in $W^c_{\mathrm{aug}}$, which holds only when $\lambda(s) \subseteq s = u$. Thus $\phi \in u$.
- **Case 2 ($s \neq u$):** Pick a separating formula $\delta \in s \setminus u$ (`¬δ ∈ u`). Set $\alpha := \phi \lor \delta$. Then $\alpha \in s$, and since $\phi \in \lambda(s)$ and $\lambda(s)$ is closed under tautological weakening, $\alpha \in \lambda(s)$, i.e. $\boxdot_{\psi_1} \alpha \in s$. Instantiating $\mathbf{A4^{\trianglecdot}_2}$ at $(\alpha, \psi_1, \psi_2)$ yields $\boxdot_{\psi_1}(\boxdot_{\psi_2} \alpha) \in s$, so $\boxdot_{\psi_2} \alpha \in \lambda(s) \subseteq t$. Since $\neg \trianglecdot \psi_2 \in t$, we obtain $\alpha \in \lambda(t) \subseteq u$, so $(\phi \lor \delta) \in u$. Together with $\neg \delta \in u$, $\phi \in u$.

**Conclusion of Theorem 2.** Set $(W^c_{\mathrm{aug}}, (R^c)^+) := \langle W^c_{\mathrm{aug}}, R^c \cup \mathrm{Id}\rangle$. By weak transitivity of $R^c$, $(R^c)^+$ is reflexive and transitive, so the underlying frame belongs to $\mathbf{S4} \subseteq \mathbf{KD4} \subseteq \mathbf{K4}$. Since $((R^c)^+)^{-T} = R^c$, Proposition `prop.invariant-ir` and the Truth Lemma show every $\mathbf{K4}^{\trianglecdot}$-consistent set $\Gamma$ is satisfied in an $\mathbf{S4}$ (hence $\mathbf{KD4}$, $\mathbf{K4}$) model. $\square$

---

## Candidate 3 (Euclidean Axiom $\mathbf{A5_{\mathrm{eucl}}}$ and Strong Completeness of $\mathbf{S5}^{\trianglecdot}$ over $\mathbf{S5}, \mathbf{KB5}$)

### Proof System $\mathbf{S5}^{\trianglecdot}$
Define $\mathbf{S5}^{\trianglecdot} := \mathbf{KB}^{\trianglecdot} + \mathbf{A4^{\trianglecdot}_2} + \mathbf{A5^{S5}_{\mathrm{nt}}} + \mathbf{A5^{S5}_{\mathrm{triv}}}$, where:
$$\mathbf{A5^{S5}_{\mathrm{nt}}}: \quad \neg \trianglecdot r \to \bigl((\neg p \land \boxdot_r p) \to \boxdot_r(\neg \trianglecdot p)\bigr),$$
$$\mathbf{A5^{S5}_{\mathrm{triv}}}: \quad \neg \trianglecdot r \to \Bigl(\bigl(p \land \neg \boxdot_r p \land \neg \boxdot_r \neg \trianglecdot p\bigr) \to \boxdot_r(\trianglecdot p \leftrightarrow \neg p)\Bigr).$$
(Additionally, $\mathbf{A5_{\mathrm{eucl}}}: \neg \trianglecdot r \to \bigl(\neg \boxdot_r p \to \boxdot_r((p \land \neg \trianglecdot q) \to \neg \boxdot_q p)\bigr)$ is valid on all $\mathbf{K5}$ frames and forces $\lambda(t) \subseteq u$ among all non-trivial pairs $(t, u)$ reachable from $s$ by applying $\alpha \lor \delta$ with $\delta \in t \setminus u$.)

### Soundness of $\mathbf{A5^{S5}_{\mathrm{nt}}}$ and $\mathbf{A5^{S5}_{\mathrm{triv}}}$ over $\mathbf{S5}$
Let $C$ be an equivalence class in an $\mathbf{S5}$-model and $w \in C$ satisfy $\neg \trianglecdot r$ (forcing $|C| \ge 3$).
- For $\mathbf{A5^{S5}_{\mathrm{nt}}}$: if $w \vDash \neg p \land \boxdot_r p$, then $w \vDash \boxdot p$ and every $v \in C \setminus \{w\}$ satisfies $p$. Since $|C| \ge 3$, each $v \in C \setminus \{w\}$ sees both $w$ ($\neg p$) and another world $u \in C \setminus \{w, v\}$ ($p$), so $v \vDash \neg \trianglecdot p$. Hence $w \vDash \boxdot_r(\neg \trianglecdot p)$.
- For $\mathbf{A5^{S5}_{\mathrm{triv}}}$: if $w \vDash p \land \neg \boxdot_r p \land \neg \boxdot_r \neg \trianglecdot p$, then some $v \in C \setminus \{w\}$ satisfies $\trianglecdot p$, and some $z \in C \setminus \{w\}$ satisfies $\neg p$. If $v \vDash p$, then $v \neq z$ and $v$ sees both $w$ ($p$) and $z$ ($\neg p$), contradicting $v \vDash \trianglecdot p$. Thus $v \vDash \neg p$. Because $v \vDash \trianglecdot p$ and $v$ sees $w$ ($p$), every world $x \in C \setminus \{v\}$ satisfies $p$; furthermore, since $|C| \ge 3$, every $x \in C \setminus \{v, w\}$ sees both $v$ ($\neg p$) and $w$ ($p$), so $x \vDash \neg \trianglecdot p$. Therefore every $x \in C \setminus \{w\}$ satisfies $\trianglecdot p \leftrightarrow \neg p$, yielding $w \vDash \boxdot_r(\trianglecdot p \leftrightarrow \neg p)$.

### Strong Completeness of $\mathbf{S5}^{\trianglecdot}$
1. **Non-trivial Symmetry via $\trianglecdot\text{B}$:** Let $s, t$ be non-trivial MCSs with $\neg \trianglecdot \psi_1 \in s$, $\neg \trianglecdot \psi_2 \in t$, and $\lambda(s) \subseteq t$. Suppose $\alpha \in \lambda(t)$ ($\boxdot_{\psi_2} \alpha \in t$) and for contradiction $\neg \alpha \in s$. Instantiate Fan's axiom $\trianglecdot\text{B}$ at $s$ with $\phi = \neg \alpha$, $\psi = \neg \psi_2$. Letting $A := \trianglecdot(\neg\alpha) \land \trianglecdot(\neg\alpha \to \neg\psi_2) \land \neg\trianglecdot(\neg\psi_2) \equiv \boxdot_{\psi_2}\alpha \land \neg\trianglecdot \psi_2 \in t$, choices $\chi = \bot$ and $\chi = \neg \psi_1$ yield $\trianglecdot(\neg A) \in s$ and $\trianglecdot(\psi_1 \to \neg A) \in s$, i.e. $\neg A \in \lambda(s) \subseteq t$, contradicting $A \in t$. Thus $\lambda(t) \subseteq s$.

2. **Trivial-Neighbor Collapse:** Suppose $s$ is non-trivial ($\neg \trianglecdot \psi \in s$) and $\lambda(s) \subseteq t$ for some *trivial* MCS $t$ ($\forall \chi,\, \trianglecdot \chi \in t$).
   - By $\mathbf{A5^{S5}_{\mathrm{nt}}}$, if $\phi \in \lambda(s)$ and $\neg \phi \in s$, then $\neg \trianglecdot \phi \in \lambda(s) \subseteq t$, impossible; hence $\lambda(s) \subseteq s$ (so $s$ gets two copies $(s,+), (s,-)$ in $W^c_{\mathrm{aug}}$).
   - **Uniqueness Claim (`{u ∈ MCS : λ(s) ⊆ u} = {s, t}`):** Suppose for contradiction there exists $u \in \mathrm{MCS}$ with $\lambda(s) \subseteq u$ and $u \notin \{s, t\}$. Choose $\delta \in s \setminus u$ (`¬δ ∈ u`) and $\alpha \in t \setminus u$ (`¬α ∈ u`). Define $\gamma := \delta \lor \alpha$. Then $\gamma \in s$ (from $\delta \in s$), $\neg \gamma \in u$ (from $\neg \delta \land \neg \alpha \in u$), $\gamma \in t$ (from $\alpha \in t$), and $\trianglecdot \gamma \in t$ (as $t$ is trivial). Thus $\neg \boxdot_\psi \gamma \in s$ and $\neg \boxdot_\psi \neg \trianglecdot \gamma \in s$. Applying $\mathbf{A5^{S5}_{\mathrm{triv}}}$ to $p = \gamma$ at $s$ yields $(\trianglecdot \gamma \leftrightarrow \neg \gamma) \in \lambda(s) \subseteq t$, contradicting $\gamma \in t$ and $\trianglecdot \gamma \in t$.

3. **Equivalence-Class Partition:** Partition all MCSs into three disjoint component types:
   - *Type A:* For each non-trivial $s$ admitting a trivial extension $\lambda(s) \subseteq t$, $\{u \mid \lambda(s) \subseteq u\} = \{s, t\}$. Forming the 3-clique $C_s = \{(s,+), (s,-), (t,0)\}$ preserves the Truth Lemma at $(s,+), (s,-)$ (since $R^{-T}(s,\pm) = \{(s,\mp), (t,0)\}$ realizes both $s$ and $t$, the only extensions of $\lambda(s)$) and at $(t,0)$ (whose two distinct neighbors $(s,+)$ and $(s,-)$ share the identical MCS $s$, validating $\trianglecdot \chi$ for every $\chi$). Moreover, no other non-trivial $s' \neq s$ can see $s$ or $t$: if $\lambda(s') \subseteq t$, Type A forces $\{s', t\} = \{u \mid \lambda(s') \subseteq u\}$ and $\lambda(s) \subseteq s'$ via $\trianglecdot\text{B}$ if $s' \neq s$, giving $s' \in \{s, t\}$, contradiction; if $\lambda(s') \subseteq s$, $\trianglecdot\text{B}$ gives $\lambda(s) \subseteq s'$, impossible since $s' \notin \{s, t\}$.
   - *Type B:* Connected components of non-trivial MCSs having no trivial $\lambda$-extensions. By `△·B` symmetry + `Lemma 2.2` weak transitivity on $W^c_{\mathrm{aug}}$, each component with reflexive closure is a complete equivalence class satisfying the Truth Lemma.
   - *Type C:* Remaining isolated trivial MCSs $(t, 0)$ given singleton reflexive loops $\{(t, 0)\}$.
   Every component is an equivalence class, and the reflexive-closure model belongs to $\mathbf{S5} \subseteq \mathbf{KB5}$. $\square$

---

## Finite verification

There are 2 + 16 + 512 + 65,536 = 66,066 labelled relations on one through four worlds. Table 1 in the paper gives the distinct reductions for each order. At order four, 3,994 transitive relations yield 355 reductions. There are 15 equivalence relations on four worlds and 52 on five worlds. The fifth-order test covers 52 × 32,768 = 1,703,936 frame and valuation pairs. See the verification appendix for the programs and the distinction between numerical checks and general proofs.
