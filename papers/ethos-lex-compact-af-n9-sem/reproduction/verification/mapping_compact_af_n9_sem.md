# Verification Mapping — `COMPACT_AF_N9_SEM`

STATUS: COMPLETE

| Claim / Lemma | Mathematical Statement | Lean 4 Symbol / Checker Artifact |
| --- | --- | --- |
| `C1` Looplessness | Compactness under any conflict-free subsemantics forces $R(u, u) = \mathrm{false}$. | `CompactAFN9Sem.compact_loopless` (`0` axioms) |
| `C1` Extension Collapse | Whenever $\mathrm{stb}(F) \neq \emptyset$, $\mathrm{sem}(F) = \mathrm{stb}(F)$ and $\mathrm{stg}(F) = \mathrm{stb}(F)$. | `CompactAFN9Sem.sem_eq_stb_of_nonempty`, `stg_eq_stb_of_nonempty` (`0` axioms) |
| `C1` Sem $\implies$ Adm Compact | Every `sem`-compact AF is admissible-compact (`admCompact`). | `CompactAFN9Sem.sem_compact_implies_adm_compact` (`0` axioms) |
| `C1` Relabeling Invariance | Bijective relabeling preserves `isAdm`, `admCompact`, and nonemptiness of `stb`. | `CompactAFN9Sem.relabel_preserves_admCompact`, `relabel_preserves_stb_iff` (`0` axioms) |
| `C1` Richardson (1953) Kernel Theorem | Any loopless $n=9$ AF with $\mathrm{stb}(F)=\emptyset$ has a simple directed odd cycle of length $k \in \{3, 5, 7, 9\}$. | `CompactAFN9Sem.closedOdd_has_simple`, `richardson_kernel_list`, `richardson_odd_cycle`, `admCompact_no_stb_odd_cycle_n9` (`0 sorryAx`) |
| `C1` $n=9$ Witness Controls | `F_prf9` is `prf`-compact with `prf != stb`; `F_na9` is `sem=stb`-compact and non-analytic. | `CompactAFN9Sem.f_prf9_*`, `f_na9_*` (`by decide`) + `verify_compact_af_n9_sem.py` |
| `C2` Exhaustive $n=9$ Closure | No `adm`-compact $n=9$ AF with odd cycle $k \in \{3, 5, 7, 9\}$ has $\mathrm{stb}(F) = \emptyset$; hence $\Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(9) = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(9)$ and $n_{\min} \in [10, 24]$. | `verify_compact_af_n9_sem.py` deterministic CNF + pure-RUP LRAT replay (`raw/n9_c{9,7,5,3}.lrat.xz`, `posctrl=3/3`, `negctrl=4/4`) |
