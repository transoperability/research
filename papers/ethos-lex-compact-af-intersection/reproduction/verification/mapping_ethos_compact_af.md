# Mapping Document — `ETHOS_LEX_COMPACT_AF_INTERSECTION`

STATUS: COMPLETE

## Correspondence to Dung Abstract Argumentation & Compact Signatures
- **Target Open Problem:** Linsbichler (TU Wien PhD 2017 §3.3), Baumann et al. (AIJ 241, 2016 / DBAI-TR-2016-102 §6.2), Baumann (arXiv:2003.00767 Conjecture 4.47):
  $$\Sigma^{\mathrm{prf}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}} \subseteq \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}, \qquad \Sigma^{\mathrm{sem}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}} = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}.$$
- **Lean 4 Mapping (`proof_files/CompactAFIntersection.lean`):**
  - `isCF`, `isAdm`, `isStb`, `isStg`, `isSem` formalize conflict-free, admissible, stable, stage, and semi-stable extensions on any finite `n`-argument framework `(Nat -> Nat -> Bool)` guarded by `u < n`, without Mathlib.
  - `compact_loopless` proves every compact framework under any conflict-free subsemantics has zero self-attacks (`R u u = false`).
  - `stg_eq_stb_of_nonempty` and `sem_eq_stb_of_nonempty` prove $\mathrm{stb}(F) \neq \emptyset \implies \mathrm{stg}(F) = \mathrm{stb}(F)$ and $\mathrm{sem}(F) = \mathrm{stb}(F)$, giving $\Sigma^{\mathrm{stb}}_{\mathrm{CAF}} \subseteq \Sigma^{\mathrm{sem}}_{\mathrm{CAF}} \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}$.
  - `f2_exact_stb`, `f2_is_compact`, and `f2_impossible_for_any_symmetric_graph` certify the minimal 7-edge 6-argument framework $F_2$ realizing `[[0,1,4],[0,2,5],[0,4,5],[1,2,3]]` cleanly as a compact stable signature impossible for any undirected graph $H$.
- **Python & C++ Exhaustive Enumeration (`verification/verify_ethos_compact_af_v1.py`, `raw/ethos_af_n6.cpp`):**
  - Recomputes all `2 + 16 + 512 + 65,536` labeled frameworks ($n = 1..4$) and all `9,608` canonical loopless $n = 5$ frameworks (`raw/canon5_9608.txt`), verifies `156` undirected MIS signatures at $n=6$, checks $F_1, F_2$ (`156 + 2 = 158`), and links the `1,540,944`-class `n=6` exhaustive log (`raw/n6_exhaustive_1540944.log`).
