# Trust base

- **Lean [L]:** Lean 4.35.0 core (no Mathlib). Witness theorems use `decide` only (kernel reduction, no axioms). The bridge and soundness theorems use `propext`, `Quot.sound`. The predicate `resolvesB` is the computable model; `witness_resolves` states its meaning (legal questions, injective answer vector on the box `[n0]×[n1]×[n2]×[n3]` with the score "number of agreeing pegs").
- **DRAT [C]:** drat-trim (vendored source `vendor/drat-trim.c`) and the CNF files produced by `code/encoder.py`; the SAT solver is not trusted.
- **Encoding and symmetry breaking [H]:** the paper's argument; the symmetry-breaking rows are justified by hand.
- **Python:** 3.11+ without `-O`.
- **Literature [P]:** Cáceres et al. 2007; Gledel–Jäger 2024; Jäger–Drewes 2020; Bailey 2015.
