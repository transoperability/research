# ROUND 37 BLIND SEALED PREDICTIONS — `ETHOS-LEX-compact-af-signature-intersection`

- **Timestamp (Before Any Computation):** `2026-11-28 17:32 KST`
- **Target:** `ETHOS-LEX-compact-af-signature-intersection` (Linsbichler TU Wien PhD 2017 §3.3, Baumann et al. AIJ 2016 / DBAI-TR-2016-102 §6.2 Conjecture, Baumann arXiv:2003.00767 Conjecture 4.47)
- **Conjectures:**
  1. $\Sigma^{\mathrm{prf}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}} \subseteq \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}$
  2. $\Sigma^{\mathrm{sem}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}} = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}$
- **No Prior Exhaustive Data:** Per card verification, no prior tool (`UNREAL`, `NWJ`, `Mailly`) computed the exhaustive compact signature intersection tables for $\mathrm{stg}, \mathrm{sem}, \mathrm{prf}, \mathrm{stb}$.

---

## Predictions (Concrete & Falsifiable)

### P1. Complete Exhaustive Settlement for $n \le 4$ (`65,536` + `512` + `16` + `2` AFs)
Across ALL finite argumentation frameworks $F = (A, R)$ with $1 \le |A| \le 4$ (including self-attacks):
- **Prediction:** Zero counterexamples exist to either conjecture at $n \le 4$, i.e., $|\Sigma^{\mathrm{prf}}_{\mathrm{CAF}}(n) \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n) \setminus \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)| = 0$ and $|\Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(n) \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n) \setminus \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)| = 0$.
- *Falsification:* Existence of any extension-set $S$ on $n \le 4$ arguments realizing both compact $\mathrm{stg}$ and $\mathrm{prf}$ (or $\mathrm{sem}$) without any compact $\mathrm{stb}$-realization.

### P2. Exhaustive Symmetry-Reduced $n = 5$ Settlement (`` C++, `S_5` canonicalization)
Enumerating ALL `S_5`-non-isomorphic 5-argument digraphs (approx. `1.05M` non-isomorphic digraphs with self-loops, partitioned via `n=5` canonical certificates + Prop. 39 non-analytic filtering):
- **Prediction:**
  1) Exact census of all compact signatures at $n=5$ will satisfy $\Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(5) \subsetneq \Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(5) \subsetneq \Sigma^{\mathrm{prf}}_{\mathrm{CAF}}(5)$ and $\Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(5) \subsetneq \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(5)$;
  2) We will exhaustively determine whether ANY $n=5$ extension-set violates either conjecture (prior expectation: `0` violations at $n=5$, OR if a minimal counterexample exists at $n=5$, our scan will return explicit witness frameworks $(F_{\mathrm{stg}}, G_{\sigma})$ settling the 2016 conjecture unconditionally!).

### P3. Proposition 39 Non-Analytic Separation Census (`DBAI-TR-2016-102` §6.2)
For every $n \in \{2, 3, 4, 5\}$, we will count exact isomorphism classes of compact frameworks that are non-analytic under $\mathrm{sem}$ and $\mathrm{prf}$ (containing implicit conflicts where adding an attack changes neither $\mathrm{sem}$ nor $\mathrm{prf}$), showing strictly positive fraction of non-analytic compact AFs at $n \ge 4$ even when $\Sigma^{\mathrm{sem}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}} = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}$ holds.

### P4. Pure `Init` Lean 4 Kernel Formalization (`0 sorryAx`)
We will prove in pure `Init` Lean 4 that for every finite AF $F = (A, R)$ with nonempty $\mathrm{stb}(F)$, every stable extension is both admissible and conflict-free with maximal range $A$, proving $\mathrm{sem}(F) = \mathrm{stb}(F)$ and $\mathrm{stg}(F) = \mathrm{stb}(F)$, hence $\Sigma^{\mathrm{stb}}_{\mathrm{CAF}} \subseteq \Sigma^{\mathrm{sem}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}$ and $\Sigma^{\mathrm{stb}}_{\mathrm{CAF}} \subseteq \Sigma^{\mathrm{prf}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}$ unconditionally.
