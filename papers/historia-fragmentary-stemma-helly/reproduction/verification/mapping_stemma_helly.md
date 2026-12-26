# Mapping Audit: Fragmentary Stemma Cutting-Plane Helly Obstruction

Paper: Christophe Jurczak, *Testing stemmata against the evidence: Exact optimisation, evidence maps and Bédier's question*, arXiv:2611.37754v1 [cs.DL], 27 Nov 2026 (§2.2–§2.3).
Prior Literature: Steel (1992), Shutters et al. (2013) (*200* incompatible triples of partial splits on *n = 5* unrooted witnesses, *0* on *n = 4*).

## Exact Formal Correspondence

1. **Manuscript Tradition Model (`PartialFamily n`, `RootedCompat`, `UnrootedCompat`)**:
   - Observed witnesses `0 .. n-1` correspond to `Fin n`.
   - Each shared reading at a fragmentary locus proposes `(pos, neg)` where `pos` lists witnesses exhibiting the state (`1`), `neg` lists witnesses exhibiting a distinct state (`0`), and illegible/absent witnesses (`*`) satisfy `pos v = false ∧ neg v = false`.
   - `Extends full p` models extending partial family `p` to a complete split/clade `full : Fin n -> Bool`.
   - Rooted stemma compatibility (`RootedCompat`) corresponds exactly to laminarity (disjoint or nested away from fixed reference lemma $\omega$).
   - Unrooted stemma compatibility (`UnrootedCompat`, Buneman 1971 four-gamete condition) holds iff at least one of `(1,1), (1,0), (0,1), (0,0)` does not occur across all `n` witnesses.

2. **Exact Pin-Root Projection Theorem (`pinRoot`, `orientAway_extends`, `unrooted_compat_implies_rooted_compat`)**:
   - In Jurczak §2.2, rooting adds the reference text $\omega$ as one extra witness.
   - `pinRoot` places $\omega = n$ on the `neg` side of every partial family, proving exact equivalence between rooted completions on `Fin n` and unrooted completions on `Fin (n + 1)` (`unrooted_cascade_unsat`, `unrooted_cascade_loo_sat`).

3. **Zero Proxy Gaps**:
   - Every finite census (`rooted n=4,5`; `unrooted n=5,6`), constructive LOO witness (`U_3 .. U_8`), unweighted MWIS cutting-plane hierarchy (`M_hier`: `12 > 11 > 10 > 9`), and DRAT UNSAT refutation (`s5_unrooted`, `u4_unrooted`, `u5_unrooted`) is checked against exact first-principles definitions without heuristic relaxation.

STATUS: COMPLETE

## Kernel declarations

```lean
theorem cascade_unsat (k : Nat) (hk : 3 ≤ k)
    (C : Fin k → Fin (k + 1) → Bool)
    (hext : ∀ j : Fin k, Extends (C j) (cascade k hk j))
    (hcomp : ∀ i j : Fin k, i.val < j.val → RootedCompat (C i) (C j)) :
    False
```

```lean
theorem cascade_loo_sat (k : Nat) (hk : 3 ≤ k) (r : Fin k) :
    (∀ j : Fin k, j ≠ r → Extends (looWitness k r j) (cascade k hk j)) ∧
    (∀ i j : Fin k, i ≠ r → j ≠ r → RootedCompat (looWitness k r i) (looWitness k r j))
```

```lean
theorem unrooted_cascade_unsat (k : Nat) (hk : 3 ≤ k)
    (S : Fin k → Fin (k + 2) → Bool)
    (hext : ∀ j : Fin k, Extends (S j) (pinRoot (cascade k hk j)))
    (hcomp : ∀ i j : Fin k, i.val < j.val → UnrootedCompat (S i) (S j)) :
    False
```

```lean
theorem unrooted_cascade_loo_sat (k : Nat) (hk : 3 ≤ k) (r : Fin k) :
    let W : Fin k → Fin (k + 2) → Bool := fun j v =>
      if h : v.val < k + 1 then looWitness k r j ⟨v.val, h⟩ else false
    (∀ j : Fin k, j ≠ r → Extends (W j) (pinRoot (cascade k hk j))) ∧
    (∀ i j : Fin k, i ≠ r → j ≠ r → UnrootedCompat (W i) (W j))
```

