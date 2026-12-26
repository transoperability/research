# Replay record, 22 November 2026

| Check | Fresh scope | Archived or separate |
| --- | --- | --- |
| Legal resolving lists and full score vectors | 114/114, 34,079 legal secrets, direct Python replay | All lists in this ZIP |
| Lean upper bounds | 114/114 declarations checked with kernel reduction, no axioms reported | Lean source and toolchain pin in this ZIP |
| Projection counterexample and (39,67,8) table | (3,3,4,5) exhausted by the supplied classification script and one six-question witness. Table recomputed over 114/114 rows. | The triple values have separate provenance in the data table. |
| Lower-bound DRAT replay or regeneration | 2/114 in this replay. Retained (3,3,4,7) at five questions and newly generated (2,2,2,9) at seven questions. | Older accepted replays cover 114/114. Twelve original CNF/DRAT pairs are retained separately. The other cases have a regeneration route. |

The regenerated (2,2,2,9) CNF matched the original SHA-256 `ff005e20278f58349c2a7d7c0850bd73162bafdf71dba7514c5bfd6b59298ca0`. Kissat returned 20. The DRAT checker reported `s VERIFIED` in 0.072 seconds, excluding generation and solving. The separate retained (3,3,4,7) checker reported `s VERIFIED` in about a second.
