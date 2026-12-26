# Impossibility and Sharp Dichotomy for Separating $\mathcal{L}$-General Models in Variant 3 of Gödel's Ontological Argument

**Target:** C. Benzmüller, *"Proofs Without Nominals: Gödel's Ontological Argument, its Shallow Embedding, and the Open Questions of the Monatshefte Notes"* (`arXiv:2609.36279v5 [cs.LO]`, 2026-11-01, §8.8 *What stays open*, Question 3: *"whether a separating model exists for variant 3"*, and Question 1 side condition $(\dagger)$ of Theorem 17).
**Scope Note:** All statements below concern the formal modal object language $\mathcal{L}$ (`Definition 1`) and its $\mathcal{L}$-general Kripke semantics (`Definition 2`), NOT empirical or metaphysical claims outside those formal systems.

---

## Theorem 1 (No Separating $\mathcal{L}$-General Model for Variant 3 under `Ax1Gen`, or under `Ax1GenTwo + Th4 + (†)`)
Let $M = (W, r, D, \mathit{existsAt}, \mathcal{P}, \{P_\tau\})$ be any $\mathcal{L}$-general model (`Definition 2`, $W \neq \emptyset, D \neq \emptyset$) satisfying the definitions of **Variant 3** (`§2.2`: $\varphi \supset_{N3} \psi := \Box(\varphi \neq (\lambda x.\bot) \wedge \forall^E y.\,\varphi y \supset \psi y)$, $\varphi \mathrel{\mathit{Ess}}_3 x := \forall \psi.\,\psi x \supset (\varphi \supset_{N3} \psi)$, $E x := \forall \varphi.\,\varphi \mathrel{\mathit{Ess}}_3 x \supset \Box\exists^E y.\,\varphi y$, $G x := \forall \varphi.\,\mathcal{P}\varphi \supset \varphi x$) together with `Ax2a` ($\vee^e$), `Ax2b`, `Ax3`, `Ax4` and EITHER:
- **(i) `Ax1Gen`** (`Notes` Variant 3), OR
- **(ii) `Ax1GenTwo + Th4 + (†)`** (`Theorem 17`).

Then $P_\sigma = \{\emptyset, W\}$ identically, $\mathsf{D}W = \bot$, $\mathsf{Atom}\,W = \top$, and the separating sentence $\varphi_{\mathrm{sep}} := \mathsf{A}\,\exists p.\,(\mathsf{Atom}\,p \wedge p)$ of Example 21 holds at every world of $M$. Consequently, **no separating $\mathcal{L}$-general model exists** for Variant 3 in either setting.

### Proof
1. **Hybrid-free inheritance via Proposition 20:**
   - Under `Ax1Gen`, Variant 3 admits verified hybrid-free proofs (passing whole-term audit) of `G_ex` (`Theorem 8(c)`), Modal Collapse `MC_K` ($\forall q.\, q \supset \Box q$, `L2889–2893`), and `Lemma 10 (Reach_K)` (`L3262–3447`).
   - Under `Ax1GenTwo + Th4 + (†)`, `Theorem 17(b)` gives hybrid-free proofs of `G_ex_Two` and `MC`, and the proof of `Lemma 10 (Reach_K)` (`L3308–3447`) transfers verbatim because it uses only `G_ex`, `Ax3`, `Lemma 9 (Serial)` (from `Ax2a, Ax3, Ax4`), and the Variant 3 definitions (`Ess_3`, `E`).
   - By `Proposition 20` (`Soundness over L-general models`, `L8557–9056`), `Reach_K` and `MC` hold in $M$ with quantifiers ranging over $\{P_\tau\}$.
2. **Collapse of $P_\sigma$ to $\{\emptyset, W\}$:**
   - Suppose for contradiction there exists $p \in P_\sigma$ with $p \neq \emptyset$ and $p \neq W$. Choose $w_0 \in p$ and $w_1 \in W \setminus p$.
   - Because $M$ is closed under $\mathcal{L}$-terms with parameters from $\{P_\tau\}$ and $D \neq \emptyset$, the constant properties $\varphi_p := \lambda y.\, p$ and $\varphi_{\neg p} := \lambda y.\, (W \setminus p)$ both belong to $P_{\iota \to \sigma}$ and are non-empty.
   - Applying `MC` to $p \in P_\sigma$ at $w_0 \in p$ yields $\forall v \in W.\, w_0 r v \implies v \in p$.
   - Conversely, pick any $z \in D$; then $\varphi_{\neg p}\, z\, w_1$ holds since $w_1 \in W \setminus p$. By `Reach_K` applied to $\varphi_{\neg p}$ and world $w_0$, there exist $v \in W$ with $w_0 r v$ and $y \in D$ with $\varphi_{\neg p}\, y\, v$, i.e., $v \in W \setminus p$, contradiction.
   - Hence $P_\sigma = \{\emptyset, W\}$.
3. **Truth of $\varphi_{\mathrm{sep}}$ in $P_\sigma = \{\emptyset, W\}$:**
   - Recall Benzmüller's object-language definitions (`L8331, L8388`):
     $$\mathsf{D}\psi := \exists q \in P_\sigma.\ \neg q \wedge \bigl((q \wedge \psi) \neq \bot\bigr), \qquad \mathsf{Atom}\,\psi := (\psi \neq \bot) \wedge \neg\bigl((\psi \wedge \mathsf{D}\psi) \neq \bot\bigr).$$
   - For $\psi := W \in P_\sigma$: neither $q = \emptyset$ (which has $(q \wedge W) = \emptyset = \bot$) nor $q = W$ (where $\neg W = \emptyset$) witnesses $\mathsf{D}W$ at any world. Hence $\mathsf{D}W = \bot$, regardless of $|W|$.
   - Therefore $\mathsf{Atom}\,W = (W \neq \bot) \wedge \neg(\bot \neq \bot) = \top$ everywhere, so $\varphi_{\mathrm{sep}} = \mathsf{A}\,\exists p.\,(\mathsf{Atom}\,p \wedge p)$ is true at every world of $M$. $\square$

---

## Theorem 2 (Sharp Boundary: Binary `Ax1` Only Admits an Atomless Separating Model, Whereas Finite/Block Cores Already Collapse)
1. **Positive Separation for Binary `Ax1` (without `Ax1Gen` / `Ax1GenTwo`):**
   Take $W := \mathbb{R} \setminus \mathbb{Q}$ (`§8.6 L9609–9622`), total accessibility $r := W \times W$, single entity $D := \{d_0\}$ with $\mathit{existsAt}(d_0, w) = \top$ everywhere, $G := \mathrm{Aut}(\mathbb{R}, \mathbb{Q}, <)$, $P_\tau :=$ hereditarily finitely supported objects ($P_\sigma =$ finite unions of open rational gaps $(a, b) \cap W$), and the world-independent right-ray ultrafilter $\mathcal{P}_w(S) :\iff \exists q \in \mathbb{Q}.\ (q, +\infty) \cap W \subseteq S$. Then:
   - $P_\sigma$ has no atoms, so $\varphi_{\mathrm{sep}}$ fails at every world.
   - For every nonempty $S \in P_\sigma$ and $w \in S$, choosing a smaller rational subgap $\psi \subsetneq S$ around $w$ shows $S \not\subseteq \psi$, so no property is an essence of $d_0$; hence $E = \lambda x.\top \in \mathcal{P}_w$ (`Ax3`), and `Ax1` (finite intersection of right-rays), `Ax2a`, `Ax2b`, `Ax4` all hold everywhere.
   - Thus infinite conjunction (`Ax1Gen` or `Ax1GenTwo`) is strictly necessary for the non-separation of Variant 3 (`Ax1GenTwo` fails here on the finitely supported family $\Phi = \{(-\infty, q_m) \cup (a, +\infty) : a \in \mathbb{Q}, a > q_m\}$).
2. **Finite & Block Core UNSAT (`Z3` Exact Verification):**
   Over finite propositional algebras (`|W| = 2, 3`, `|D| = 1, 2`, and symmetric `twins=2` block models `|W| = 4` with non-atomic worlds inside each cell), the bare Variant 3 core `Ax2a + Ax2b + Ax3 + Ax4` alone (`ax1 = False`) is `UNSAT` whenever $P_\sigma \neq \{\emptyset, W\}$ because any minimal non-empty element of finite $P_\sigma$ induces a vacuously/locally trapped essence.
