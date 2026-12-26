# Trust base

What a reader must trust to accept each level of claim.

- **Lean [L]:** Lean 4.35.0 kernel (pinned in `lean-toolchain`), no Mathlib. Axiom printed: `propext`. The Lean files check the concrete Boolean predicates of the printed codes; the predicates are written to match the definitions in the manuscript (closed neighbourhoods `N[v]`, codeword sets `I(v) = N[v] ∩ C`) and should be read against them.
- **DRAT [C]:** `drat-trim` (any build that prints `s VERIFIED`), the CNF files whose SHA-256 is recorded, and the encoding audit (`replay.py encoding`) that rebuilds every clause from Hamming distances. The SAT solver that produced the proofs is not trusted.
- **VeriPB [C]:** VeriPB 2.3.0 and the OPB files rebuilt by the encoding audit. Both branches are needed. Version 2.3.0 may warn that deletion checks are unchecked in one branch; the refutation status is still checked.
- **Python finite checks:** Python 3.10+ standard library only; the scripts recompute from the vertex labels 0–63.
- **Published theorem [P]:** Honkala, Laihonen and Ranto (2004), Theorem 15, for M^LD(6) ≥ 16 (the DRAT route is independent of it).
- **Symmetry units.** `lid13-anchored` and `ld15-anchored` add only the unit x0 = 1 (translation: any code can be moved to contain 0). `lid14-isolated` fixes an isolated codeword at 0, `ld16-edge` an edge at {0,1}. The OPB branches use the reductions stated in Section 6 of the manuscript, with the weight rows inside the files.
- **Human proof [H]:** the component-share argument of the manuscript.
