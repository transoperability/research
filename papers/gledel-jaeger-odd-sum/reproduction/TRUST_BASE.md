# Trust base

- **Lean [L]:** Lean 4.35.0 kernel and core library (no Mathlib), pinned by `lean-toolchain`. Axioms printed per theorem. The models in `Statement.lean` are written to match the definitions in the paper and should be read against them.
- **DRAT [C]:** `drat-trim` built from the vendored source (commit 2e3b2dc0…, licence included), the CNF/DRAT hashes in `certificates.json`, and the two encoders that regenerate every CNF byte for byte. The SAT solver is not trusted. Second route (26 Nov 2026): for all eight boards the DRAT proof was converted to LRAT and accepted by cake_lpr, an LRAT checker verified in CakeML (`logs/cake_lpr_20261126/`); on that route `drat-trim` only produces the LRAT file and the trusted checker is cake_lpr.
- **Encoding [H]:** the encoding and symmetry argument in the paper and `ENCODING.md`; the generators in `encoders/` (104 and 71 lines). Spot checks, not an exhaustive validation: `crosscheck/encoders_vs_bruteforce.py` (nine smallest triples, needs python-sat) and `crosscheck/small_cases_audit.py`.
- **Python:** 3.11+, standard library.
- **Literature [P]:** Gledel–Jäger (arXiv 2408.17229 v1; Theorems 13, 14, 22, 23, 26, 30 and Lemmas 3, 5), Jäger–Drewes 2020 (Lemma 3, Lemma 4, main theorem f(n,n,n) = ⌊3n/2⌋).
