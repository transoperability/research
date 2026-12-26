# Mapping: PHYSICA_U1SQ_CHIRAL_N7 C1 <-> U1SqChiralN7.lean

STATUS: COMPLETE

- **Claim `C1` statement:** For pure $U(1)^2$ gauge theory with $n = 7$ Weyl fermions ($Y_1, Y_2 \in \mathbb{Z}^7$), there exist two explicit infinite polynomial families (`Branch 1` and `Branch 2`) identically solving all 6 anomaly cancellation equations ($\sum A_i = \sum B_i = \sum A_i^3 = \sum A_i^2 B_i = \sum A_i B_i^2 = \sum B_i^3 = 0$), satisfying strict non-degeneracy ($(A_i, B_i) \neq (0,0)$, no opposite pair $(A_i,B_i)+(A_j,B_j)=(0,0)$, all 21 pairwise determinants $A_i B_j - A_j B_i \neq 0$), and yielding infinitely many mutually $GL(2,\mathbb{Q}) \times S_7 \times \mathbb{Q}^\times$-inequivalent chiral rational lines on $X_7 \subset \mathbb{P}^6$.
- **Lean formalization (`verification/U1SqChiralN7.lean`):**
  - `anomalyCancelled (a b : Vec7) : Prop` encodes the exact 2 linear and 4 cubic $U(1)^2$ anomaly cancellation sums.
  - `nonDegenerateChiral (a b : Vec7) : Prop` encodes `allColsNonzero`, `noOppositePair`, and `pairwiseNonParallel` across all $\binom{7}{2} = 21$ fermion pairs.
  - `branch1_anomaly_cancelled` & `branch2_anomaly_cancelled` prove all 6 anomaly equations vanish identically for all $(p, q) \in \mathbb{Z}^2$ (`grind`, no `sorryAx`).
  - `branch1_nonDegenerate` proves non-degeneracy of `(familyA p q, branch1B p q)` for all integers $p \ge 1, q \ge 1$.
  - `branch2_nonDegenerate` proves non-degeneracy of `(familyA p q, branch2B p q)` for all integers $q \ge 1, p \ge 2q$.
  - `branch1_ratio_strictly_increasing` proves that for $q = 1$ and $2 \le p_1 < p_2$, the $GL(2,\mathbb{Q}) \times S_7 \times \mathbb{Q}^\times$ determinant invariant $(p+1)(p+2)/p$ strictly increases with $p$, ruling out equivalence between distinct integer rays.
  - `minH3_valid` proves the exact minimal-height $H_{\min} = 3$ chiral witness `(minH3_A, minH3_B)` satisfies all equations and non-degeneracy by `decide`.
- **Scope:** Lean verifies the two families, the cross-multiplied ratio inequality and the height-three witness. The determinant invariant and the argument for minimality are given in the paper. The Python verifier checks the absence of solutions up to height two. The separate listing in the paper supplies the counts through height six. The paper does not classify all rational lines.
