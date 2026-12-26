# Proof Certificate — Compact Semi-Stable = Stable Semantics at Order $n = 9$ (`COMPACT_AF_N9_SEM`)

## 1. Main Theorem
For every finite argumentation framework $F = (A, R)$ on $|A| = 9$ arguments:
1. If $F$ is admissible-compact ($\forall u \in A,\ \exists S \in \mathrm{adm}(F),\ u \in S$) — in particular if $F$ is `prf`-compact or `sem`-compact — then **$\mathrm{stb}(F) \neq \emptyset$**.
2. Consequently, for every `sem`-compact AF $F$ on $n = 9$ arguments, $\mathrm{sem}(F) = \mathrm{stb}(F)$, and hence:
   $$\Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(9) = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(9).$$
   By isolated-argument padding (checked in Lean) and Baumann et al. (2016) Example 11 ($n = 24$), this narrows the minimum separation order to $n_{\min}(\mathrm{sem} \neq \mathrm{stb}) \in [10, 24]$.

## 2. Structural Architecture (Lean 4 + Zero-BreakID Pure-RUP LRAT)
1. **Lean 4.35.0 Formalization (`proof_files/CompactAFN9Sem.lean`, `Init`-only, `0 sorryAx`):**
   - `compact_loopless`, `sem_eq_stb_of_nonempty`, `sem_compact_implies_adm_compact`.
   - `relabel_preserves_admCompact` and `relabel_preserves_stb_iff`: any relabeling bijection preserves admissible compactness and stable existence, justifying planting a simple odd cycle on $0 \to 1 \to \dots \to k-1 \to 0$ and lexicographically sorting vertices $k, \dots, 8$ by their $2k$-bit cycle-attachment vectors $(R(u, 0), \dots, R(u, k-1), R(0, u), \dots, R(k-1, u))$.
   - **General Finite Richardson (1953) Kernel Theorem (`richardson_odd_cycle`, `admCompact_no_stb_odd_cycle_n9`):** proves constructively (without external graph libraries) via minimal in-closed source SCCs and parity reachability that any loopless $n=9$ AF with $\mathrm{stb}(F)=\emptyset$ contains a simple directed odd cycle of length $k \in \{3, 5, 7, 9\}$.
   - Exact `by decide` verification of $n=9$ boundary witnesses `F_prf9` (`prf`-compact, `prf != stb`) and `F_na9` (`sem=stb`-compact, non-analytic).
2. **Independent Zero-Trust Replay (`verification/verify_compact_af_n9_sem.py`, stdlib `-I -B -O`, `0 asserts`):**
   - Regenerates all 4 deterministic Zero-BreakID CNFs (`k = 9, 7, 5, 3`) and verifies all 4 pure-RUP LRAT proofs (`raw/n9_c9.lrat.xz`, `n9_c7.lrat.xz`, `n9_c5.lrat.xz`, `n9_c3.lrat.xz`).
   - Runs `3/3` positive controls (`F_prf9`, `F_na9`, bipartite `C_8 + iso`) and `4/4` adversarial negative controls (`C_9` non-adm-compactness, corrupted LRAT empty clause, `F_prf9` edge toggle, `F_na9` self-loop).
